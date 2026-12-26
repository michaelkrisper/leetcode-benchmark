#!/usr/bin/env python3
"""Build, test and benchmark LeetCode solutions in several languages.

Usage: ./run.py [PROBLEM ...] [--lang python,rust,...] [--reps N] [--runs N] [--no-bench] [--quick] [--wait-idle]
                [--track base|flags|tuned]
PROBLEM matches a directory under problems/ by prefix or substring (default: all).

Order of work: build and test everything; one benchmark run per language for orientation; then the
remaining runs, short problems first. The results contain every run, so the spread is visible: with 5 runs
the true median lies between the fastest and the slowest one with a probability of 94 %.

Per problem directory: spec.py (TITLE, SIGNATURE, tests, bench, check or reference) plus pure
LeetCode solution files (solution.py/.rs/.c/.cpp/.go/.js/.ts, Solution.cs). The harness around each
solution is generated from SIGNATURE by gen.py; protocol: see lib/python/lc.py.

Tracks: base = these files; flags = the same files with FLAGS (compiler and runtime options); tuned =
hand-optimized files in problems/<dir>/tuned/ with FLAGS, which may use their own types (gen.Hooks).
"""
import argparse
import copy
import functools
import hashlib
import importlib.util
import json
import math
import os
import platform
import random
import resource
import signal
import statistics
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace

import gen
from gen import LANGS

ROOT = Path(__file__).resolve().parent
LIB = ROOT / "lib"
BUILD = ROOT / "build"
RESULTS = ROOT / "results"

ENV = dict(os.environ, DOTNET_NOLOGO="1", DOTNET_CLI_TELEMETRY_OPTOUT="1",
           DOTNET_SKIP_FIRST_TIME_EXPERIENCE="1",
           # Go: 32 MB instead of 4 MB of garbage before the collector starts, similar to the other
           # runtimes. With 4 MB the test data alone keeps it busy, in parallel to the timed solutions.
           GOGC="800",
           # glibc: keep freed memory. Otherwise solutions that own and free their input (Rust) are
           # timed handing it back to the kernel, which the harness does untimed for C and C++.
           MALLOC_TRIM_THRESHOLD_=str(2**30), MALLOC_MMAP_THRESHOLD_=str(2**25))
# Options of the tracks "flags" and "tuned": for the compiler, for the program, environment of both.
# Chosen by measuring 15 problems; not worth it: PGO for C and C++, GC settings for C#,
# lower JIT thresholds for Java, any V8 option.
FLAGS = {
    "python": ([], [], {"PYTHON_JIT": "1"}),
    "rust": (["-C", "target-cpu=native", "-C", "codegen-units=1", "-C", "lto=fat", "-C", "panic=abort"], [], {}),
    "c": (["clang", "-O3", "-march=native"], [], {}),
    "cpp": (["clang++", "-O3", "-march=native"], [], {}),
    "csharp": ([], [], {"DOTNET_TieredCompilation": "0"}),
    "java": ([], ["-XX:+UseParallelGC", "-XX:+UseTransparentHugePages"], {}),
    "go": ([], [], {"GOAMD64": "v3", "GOEXPERIMENT": "simd"}),
}
# The CPU powers down its AVX unit when idle and needs about 10 us to get it back to full speed. Hooks.copy
# copies the input right before the timed call; this makes glibc do it with AVX, so all languages start alike.
TUNED_ENV = {"GLIBC_TUNABLES": "glibc.cpu.x86_rep_movsb_threshold=1000000000"}
PAUSE = BUILD / "pause"  # touch this file to hold a running benchmark, remove it to go on
FOREIGN_LIMIT = 0.25  # CPU cores used by other processes above which a timing is not trusted


def sh(cmd, cwd=None, env={}):
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, env=ENV | env, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"$ {' '.join(map(str, cmd))}\n{r.stdout}{r.stderr}".strip())


def source(lang, pdir, track):
    return pdir / ("tuned" if track == "tuned" else "") / LANGS[lang][1]


def build(lang, pdir, bdir, sig, track="base"):
    """Generate the harness for pdir's solution, compile if anything changed, return the run command."""
    src = source(lang, pdir, track)
    copts, ropts, env = (FLAGS.get(lang) if track != "base" else None) or ([], [], {})
    if track == "tuned":
        env = env | TUNED_ENV
    if not src.exists():
        raise FileNotFoundError(f"missing {src.name}")
    bdir.mkdir(parents=True, exist_ok=True)
    files = gen.harness(lang, sig, src, bdir)
    for name, text in files.items():
        f = bdir / name
        if not f.exists() or f.read_text() != text:
            f.write_text(text)
    exe = bdir / "main"
    cwd = None
    prefix = ["env", *(f"{k}={v}" for k, v in env.items())] if env else []
    if lang == "python":
        return [*prefix, sys.executable, *ropts, str(bdir / "main.py")]
    if lang == "js":
        return [*prefix, "node", *ropts, str(bdir / "main.js")]
    if lang == "rust":
        cmd = ["rustc", "--edition", "2024", "-C", "opt-level=3", *copts, "-o", exe, bdir / "main.rs"]
    elif lang == "c":
        cmd = [*(copts or ["gcc", "-O2"]), "-std=gnu11", "-I", LIB / "c", "-o", exe, bdir / "main.c", "-lm"]
    elif lang == "cpp":
        cmd = [*(copts or ["clang++", "-O2"]), "-std=c++23", "-I", LIB / "cpp", "-o", exe, bdir / "main.cpp"]
    elif lang == "go":
        cmd, cwd = ["go", "build", *copts, "-o", "main", "solution.go", "main.go", "lc.go"], bdir
    elif lang == "csharp":
        cmd = ["dotnet", "build", bdir / "main.csproj", "-c", "Release", "-o", bdir / "out", "-v", "q", *copts]
    elif lang == "java":
        cmd = ["javac", *copts, "-Xlint:none", "-encoding", "UTF-8", "-d", bdir / "out", *(bdir / f for f in files), LIB / "java" / "Lc.java"]
    elif lang == "ts":
        cmd = ["tsc", *copts, "--target", "es2023", "--lib", "es2023", "--module", "commonjs", "--strict",
               "--rootDir", ROOT, "--outDir", bdir / "out", bdir / "main.ts"]
    else:
        raise ValueError(lang)
    if lang == "csharp":
        run_cmd = [*prefix, "dotnet", *ropts, str(bdir / "out" / "main.dll")]
    elif lang == "java":
        run_cmd = [*prefix, "java", *ropts, "-cp", str(bdir / "out"), "Main"]
    elif lang == "ts":
        run_cmd = [*prefix, "node", *ropts, str(bdir / "out" / (bdir / "main.ts").relative_to(ROOT).with_suffix(".js"))]
    else:
        run_cmd = [*prefix, str(exe)]

    parts = [toolchain(lang), " ".join(map(str, cmd)), str(env) if env else "", src.read_text(), *files.values()]
    parts += [f.read_text() for f in sorted((LIB / lang).iterdir()) if f.is_file()]
    digest = hashlib.sha256("\0".join(parts).encode()).hexdigest()
    stamp = bdir / "stamp"  # digest of everything that went into the build, seconds it took
    product = bdir / "out" / "Main.class" if lang == "java" else Path(run_cmd[-1])
    if not (product.exists() and stamp.exists() and stamp.read_text().split()[0] == digest):
        stamp.unlink(missing_ok=True)
        t0 = time.perf_counter()
        sh(cmd, cwd=cwd, env=env)
        stamp.write_text(f"{digest} {time.perf_counter() - t0:.3f}\n")
    return run_cmd


@dataclass
class Proc:
    rc: int
    wall: float  # seconds
    rss: int  # peak resident set size, bytes
    out: str
    err: str
    foreign: float = 0.0  # CPU cores used by other processes meanwhile


def memtime():
    exe, src = BUILD / "memtime", LIB / "memtime.c"
    if not exe.exists() or exe.stat().st_mtime < src.stat().st_mtime:
        BUILD.mkdir(exist_ok=True)
        sh(["cc", "-O2", "-o", exe, src])
    return exe


def execute(cmd, inp, timeout=600):
    """Run cmd via lib/memtime.c (see there for why) with stdin from inp."""
    with (open(inp, "rb") as fin, tempfile.TemporaryFile() as fout, tempfile.TemporaryFile() as ferr,
          tempfile.NamedTemporaryFile("r") as rep):
        p = subprocess.Popen([str(memtime()), rep.name, *cmd], stdin=fin, stdout=fout, stderr=ferr,
                             env=ENV, start_new_session=True)
        timer = threading.Timer(timeout, lambda: os.killpg(p.pid, signal.SIGKILL))
        timer.start()
        try:
            p.wait()
        finally:
            timer.cancel()
        fields = rep.read().split()
        rss_kb, wall_ns, rc = (int(x) for x in fields) if len(fields) == 3 else (0, 0, p.returncode)
        fout.seek(0)
        ferr.seek(0)
        return Proc(rc, wall_ns / 1e9, rss_kb * 1024,
                    fout.read().decode(errors="replace"), ferr.read().decode(errors="replace"))


def write_input(path, reps, cases):
    with open(path, "w") as f:
        f.write(f"{reps}\n{len(cases)}\n")
        for args in cases:
            for a in args:
                f.write(json.dumps(a, separators=(",", ":"), ensure_ascii=False) + "\n")


def solve_ns(err):
    for line in err.splitlines():
        if line.startswith("solve_ns"):
            return [int(x) for x in line.split()[1:]]
    raise RuntimeError("no solve_ns line in stderr:\n" + err)


def timer_ns(err):
    for line in err.splitlines():
        if line.startswith("timer_ns"):
            return int(line.split()[1])
    return 0


def short(x, n=120):
    s = json.dumps(x, separators=(",", ":"), ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."


def same(a, b, tol=1e-5):
    """Deep equality; floats within an absolute 1e-5 like LeetCode (plus a tiny relative slack for
    huge magnitudes), bools never equal numbers."""
    if type(a) is bool or type(b) is bool:
        return type(a) is type(b) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if isinstance(a, int) and isinstance(b, int):
            return a == b
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=tol)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y, tol) for x, y in zip(a, b))
    return a == b


def checker(spec):
    """check(args, got) -> True | message, from spec.check or spec.reference."""
    if hasattr(spec, "check"):
        return spec.check
    if hasattr(spec, "reference"):
        def check(args, got):
            want = spec.reference(*copy.deepcopy(args))
            return True if same(got, want) else f"expected {short(want)}"
        return check
    raise RuntimeError("spec.py needs check(args, got) or reference(*args)")


def verify(check, cases, out):
    """Return list of failure messages (empty = all passed)."""
    lines = out.splitlines()
    if len(lines) != len(cases):
        return [f"expected {len(cases)} output lines, got {len(lines)}"] * len(cases)
    fails = []
    for k, (args, line) in enumerate(zip(cases, lines)):
        try:
            got = json.loads(line)
        except json.JSONDecodeError:
            fails.append(f"case {k}: unparsable output {line[:80]!r}")
            continue
        verdict = check(args, got)
        if verdict is not True:
            fails.append(f"case {k}: {verdict}; got {short(got)}; input {short(args)}")
    return fails


def load_spec(pdir):
    s = importlib.util.spec_from_file_location(f"spec_{pdir.name}", pdir / "spec.py")
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    return mod


def cpu_busy():
    """CPU seconds used by the whole machine since boot (without idle and iowait)."""
    with open("/proc/stat") as f:
        t = [int(x) for x in f.readline().split()[1:9]]
    return (sum(t) - t[3] - t[4]) / os.sysconf("SC_CLK_TCK")


def cpu_children():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return u.ru_utime + u.ru_stime


def wait_quiet(max_wait=4 * 3600):
    """Wait until other processes leave the CPU alone. The load average is no use here: it
    contains our own work and takes minutes to settle."""
    t0 = time.time()
    while time.time() - t0 < max_wait:
        busy = cpu_busy()
        time.sleep(0.5)
        used = (cpu_busy() - busy) / 0.5
        if used <= FOREIGN_LIMIT:
            return
        print(f"  waiting: other processes use {used:.1f} cores...", flush=True)
        time.sleep(10)


def timed(cmd, inp, idle):
    """execute(), repeated if other processes used too much CPU meanwhile."""
    best = None
    for _ in range(3):
        while PAUSE.exists():
            time.sleep(2)
        busy, own, t0 = cpu_busy(), cpu_children(), time.perf_counter()
        p = execute(cmd, inp)
        wall = time.perf_counter() - t0
        used = cpu_busy() - busy - (cpu_children() - own)
        p.foreign = max(0.0, used - 0.03) / wall  # 0.03: resolution of /proc/stat
        if best is None or p.foreign < best.foreign:
            best = p
        if best.foreign <= FOREIGN_LIMIT:
            break
        if idle:
            wait_quiet()
    return best


def results_dir(track):
    return RESULTS if track == "base" else RESULTS / track


def prepare(pdir, langs, track="base"):
    """Build and test all languages; returns the job for the benchmark passes."""
    spec = load_spec(pdir)
    sig = gen.parse_signature(spec.SIGNATURE)
    check = checker(spec)
    print(f"\n== {spec.TITLE} ==")
    tests = spec.tests(random.Random(1))
    work = BUILD / pdir.name
    work.mkdir(parents=True, exist_ok=True)
    write_input(work / "tests.in", 1, tests)
    write_input(work / "empty.in", 1, [])
    if track != "base":
        langs = [l for l in langs if source(l, pdir, track).exists()]
    job = SimpleNamespace(pdir=pdir, work=work, langs=langs, track=track, results_dir=results_dir(track),
                          cc="gcc" if track == "base" or "c" not in FLAGS else FLAGS["c"][0][0], title=spec.TITLE, signature=spec.SIGNATURE,
                          results={}, cmds={}, procs={}, bench_cases=0, verified=set())
    for lang in langs:
        r = job.results[lang] = {}
        print(f"  {LANGS[lang][0]:<11}", end=" ", flush=True)
        try:
            bdir = work / ("" if track == "base" else track) / lang
            cmd = build(lang, pdir, bdir, sig, track)
        except Exception as e:
            r["error"] = f"build failed: {e}"
            print(r["error"])
            continue
        stamp = bdir / "stamp"
        r["build_s"] = float(stamp.read_text().split()[1]) if stamp.exists() else 0.0
        p = execute(cmd, work / "tests.in")
        fails = verify(check, tests, p.out) if p.rc == 0 else [f"exit code {p.rc}"] * len(tests)
        r["tests_passed"], r["tests_total"] = len(tests) - len(fails), len(tests)
        print(f"tests {r['tests_passed']}/{r['tests_total']}" + ("  FAIL" if fails else ""), flush=True)
        if fails:
            r["error"] = "\n".join(fails[:5]) + ("\n" + p.err[-2000:] if p.rc else "")
            print("    " + r["error"].replace("\n", "\n    "))
        else:
            job.cmds[lang] = cmd
    return job


def bench(job, lang, runs, idle, spec, cases):
    """Measure until there are `runs` benchmark runs of the language, then update its result."""
    r, cmd = job.results[lang], job.cmds[lang]
    m = job.procs.setdefault(lang, SimpleNamespace(base=[], bench=[]))
    while len(m.base) < runs:
        m.base.append(timed(cmd, job.work / "empty.in", idle))
    while len(m.bench) < runs:
        p = timed(cmd, job.work / "bench.in", idle)
        m.bench.append(p)
        error = None
        if p.rc != 0:
            error = f"bench exit code {p.rc}\n{p.err[-2000:]}"
        else:
            digest = hashlib.sha256(p.out.encode()).digest()
            if digest not in job.verified:  # most languages and runs print exactly the same
                spec = spec or load_spec(job.pdir)
                fails = verify(checker(spec), cases or spec.bench(random.Random(2)), p.out)
                error = "bench output wrong: " + fails[0] if fails else None
                if not fails:
                    job.verified.add(digest)
        p.out = ""
        if error:
            r["error"] = error
            del job.cmds[lang]
            print(f"  {LANGS[lang][0]:<11} FAIL\n    " + error.replace("\n", "\n    "), flush=True)
            return
    # subtract the clock's own cost once per timed call (matters for sub-microsecond calls);
    # 1 ns per call is the floor, below that the difference is noise
    per_run = [max(float(job.bench_cases), statistics.median(solve_ns(b.err)) - job.bench_cases * timer_ns(b.err)) for b in m.bench]
    r["samples"] = {  # one value per process run
        "solve_ms": [round(x / 1e6, 6) for x in per_run],
        "startup_ms": [round(b.wall * 1e3, 3) for b in m.base],
        "rss_mb": [round(b.rss / 2**20, 3) for b in m.bench],
        "rep_ms": [[round(max(float(job.bench_cases), x - job.bench_cases * timer_ns(b.err)) / 1e6, 6)
                    for x in solve_ns(b.err)] for b in m.bench],  # every repetition of every run
    }
    r.update(
        solve_ms=statistics.median(per_run) / 1e6,
        per_case_us=statistics.median(per_run) / 1e3 / max(1, job.bench_cases),
        startup_ms=statistics.median(b.wall for b in m.base) * 1e3,
        rss_mb=statistics.median(b.rss for b in m.bench) / 2**20,
        base_rss_mb=statistics.median(b.rss for b in m.base) / 2**20,
        timer_ns=statistics.median(timer_ns(b.err) for b in m.bench),
        runs=len(m.bench),
        foreign_cpu=statistics.median(b.foreign for b in m.bench),
    )
    r["delta_rss_mb"] = r["rss_mb"] - r["base_rss_mb"]


def orientation(job, reps, idle):
    """First pass: one run per language."""
    spec = load_spec(job.pdir)  # not kept: its reference caches can be large
    cases = spec.bench(random.Random(2))
    job.bench_cases = len(cases)
    write_input(job.work / "bench.in", reps, cases)
    if idle:
        wait_quiet()
    for lang in list(job.cmds):
        bench(job, lang, 1, idle, spec, cases)


def write_report(job, reps, runs):
    foreign = max((r["foreign_cpu"] for r in job.results.values() if "foreign_cpu" in r), default=0.0)
    report = {
        "title": job.title,
        "problem": job.pdir.name,
        "signature": job.signature,
        "date": time.strftime("%Y-%m-%d %H:%M"),
        "machine": machine(),
        "toolchains": {l: toolchain(l, job.cc) if l == "c" else toolchain(l) for l in job.results},
        **({} if job.track == "base" else {"options": {l: options(l) for l in job.results if l in FLAGS}}),
        "bench_cases": job.bench_cases,
        "reps": reps,
        "runs": runs,
        "load": {"foreign": foreign, "suspect": foreign > FOREIGN_LIMIT},
        "results": job.results,
    }
    job.results_dir.mkdir(parents=True, exist_ok=True)
    path = job.results_dir / f"{job.pdir.name}.json"
    if path.exists():  # keep results of languages not run this time
        old = json.loads(path.read_text())
        for key in ("results", "toolchains", "options"):
            if key not in report:
                continue
            merged = {**old.get(key, {}), **report[key]}
            report[key] = {l: merged[l] for l in LANGS if l in merged}
    path.write_text(json.dumps(report, indent=2) + "\n")
    (job.results_dir / f"{job.pdir.name}.md").write_text(markdown(report))


def summary(job):
    ms = {l: job.results[l]["solve_ms"] for l in job.cmds}
    best = min(ms.values(), default=0) or 1e-9
    parts = [f"{LANGS[l][0]} {ms[l] / best:.1f}x" for l in sorted(ms, key=ms.get)]
    return f"{job.title}: {best:.2f} ms | " + ", ".join(parts)


def machine():
    cpu = ""
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    return f"{cpu or platform.processor()}, {os.cpu_count()} threads, {platform.system()} {platform.release()}"


def options(lang):
    """FLAGS as text for the report."""
    copts, ropts, env = FLAGS[lang]
    return " ".join([*(f"{k}={v}" for k, v in env.items()), *copts, *ropts])


@functools.cache
def toolchain(lang, cc="gcc"):
    cmd = {
        "python": [sys.executable, "--version"],
        "rust": ["rustc", "--version"],
        "c": [cc, "--version"],
        "cpp": ["clang++", "--version"],
        "csharp": ["dotnet", "--version"],
        "java": ["java", "--version"],
        "go": ["go", "version"],
        "js": ["node", "--version"],
        "ts": ["tsc", "--version"],
    }[lang]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=ENV)
        return (r.stdout or r.stderr).splitlines()[0].strip()
    except (OSError, IndexError):
        return "?"


def value_range(result):
    times = result.get("samples", {}).get("solve_ms", [])
    return f"{min(times):.2f} - {max(times):.2f}" if len(times) > 1 else ""


def markdown(rep):
    res = rep["results"]
    ok = {k: v for k, v in res.items() if "solve_ms" in v}
    best = min((v["solve_ms"] for v in ok.values()), default=None)
    load = rep.get("load") or {}
    lines = [
        f"# {rep['title']}",
        "",
        f"`{rep['signature']}`",
        "",
        f"{rep['date']} | {rep['machine']} | other processes: {load.get('foreign', 0):.2f} cores",
        "",
        f"Bench: {rep['bench_cases']} cases, solve time = median of {rep['reps']} reps "
        f"(summed over all cases), median of {rep['runs']} process runs (range = fastest "
        "and slowest run: the true median is in it with a probability of 94 % for 5 runs); "
        "the clock's own overhead per call is subtracted.",
        "Peak RSS = whole process (incl. runtime); baseline = same program with 0 cases; "
        "delta = peak - baseline.",
        "",
    ]
    if load.get("suspect"):
        lines += ["**Warning: machine was not idle during the benchmark; numbers may be distorted.**", ""]
    lines += [
        "| Language | Tests | Solve total (ms) | Range (ms) | Per case (us) | vs best | Startup (ms) "
        "| Peak RSS (MB) | Baseline (MB) | Delta (MB) | Runs |",
        "|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|",
    ]
    order = sorted(res, key=lambda k: res[k].get("solve_ms", float("inf")))
    for lang in order:
        v = res[lang]
        name = LANGS[lang][0]
        tests = f"{v['tests_passed']}/{v['tests_total']}" if "tests_total" in v else "-"
        if "solve_ms" in v:
            lines.append(
                f"| {name} | {tests} | {v['solve_ms']:.2f} | {value_range(v)} | {v['per_case_us']:.1f} "
                f"| {v['solve_ms'] / best:.1f}x | {v['startup_ms']:.0f} | {v['rss_mb']:.1f} "
                f"| {v['base_rss_mb']:.1f} | {v['delta_rss_mb']:.1f} | {v.get('runs', '')} |")
        else:
            err = v.get("error", "not benchmarked").splitlines()[0][:60]
            lines.append(f"| {name} | {tests} | {err} | | | | | | | | |")
    lines += ["", "Toolchains: " + "; ".join(f"{LANGS[k][0]}: {v}" for k, v in rep["toolchains"].items()), ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("problems", nargs="*")
    ap.add_argument("--lang", default=",".join(LANGS), help="comma-separated: " + ",".join(LANGS))
    ap.add_argument("--reps", type=int, default=5, help="solve repetitions per case (default 5)")
    ap.add_argument("--runs", type=int, default=5, help="process runs per measurement (default 5)")
    ap.add_argument("--no-bench", action="store_true", help="only build and test (results/ untouched)")
    ap.add_argument("--quick", action="store_true", help="only the orientation pass (one run per language)")
    ap.add_argument("--wait-idle", action="store_true",
                    help=f"wait whenever other processes use more than {FOREIGN_LIMIT} CPU cores")
    ap.add_argument("--track", choices=["base", "flags", "tuned"], default="base", help="see above (default base)")
    a = ap.parse_args()

    langs = [l.strip() for l in a.lang.split(",") if l.strip()]
    unknown = [l for l in langs if l not in LANGS]
    if unknown:
        ap.error(f"unknown language(s): {', '.join(unknown)}")
    dirs = sorted(d for d in (ROOT / "problems").iterdir() if (d / "spec.py").exists())
    if a.track == "tuned":
        dirs = [d for d in dirs if (d / "tuned").is_dir()]
    if a.problems:
        dirs = [d for d in dirs if any(d.name.startswith(p) or p in d.name for p in a.problems)]
    if not dirs:
        ap.error("no matching problems")
    reps = max(1, a.reps)
    runs = 1 if a.quick else max(1, a.runs)
    jobs = [prepare(d, langs, a.track) for d in dirs]
    failed = [f"{j.title} [{', '.join(LANGS[l][0] for l in j.langs if l not in j.cmds)}]"
              for j in jobs if len(j.cmds) < len(j.langs)]
    print(f"\n{len(jobs)} problems tested, " + (f"FAILED: {'; '.join(failed)}" if failed else "all passed"))
    if a.no_bench:
        return

    t0 = time.time()
    print("\n-- orientation: one run per language --")
    for k, job in enumerate(jobs, 1):
        orientation(job, reps, a.wait_idle)
        write_report(job, reps, 1)
        print(f"[{k}/{len(jobs)}] {summary(job)}", flush=True)
    dashboard()
    if runs > 1:
        def cost(job):
            return (runs - 1) * sum(job.procs[l].bench[0].wall + job.procs[l].base[0].wall for l in job.cmds)

        jobs = sorted((j for j in jobs if j.cmds), key=cost)
        print(f"\n-- robust: {runs} runs, about {sum(map(cost, jobs)) / 60:.0f} min --", flush=True)
        for k, job in enumerate(jobs, 1):
            if a.wait_idle:
                wait_quiet()
            for lang in list(job.cmds):
                bench(job, lang, runs, a.wait_idle, None, None)
            write_report(job, reps, runs)
            print(f"[{k}/{len(jobs)}] {summary(job)}", flush=True)
        dashboard()
    print(f"\nbenchmark took {(time.time() - t0) / 60:.1f} min")


def dashboard():
    subprocess.run([sys.executable, ROOT / "dashboard.py"])


if __name__ == "__main__":
    main()
