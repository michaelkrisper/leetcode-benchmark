#!/usr/bin/env python3
"""Measure the small changes in learn/variants/ against the normal solutions, for the learning module.

Files are named <problem number>-<change>.<extension>. Both sides are built with the options of the track
"flags", so only the code differs, and measured in turns, so slow changes of the machine affect both.
Writes learn/variants.json.

    learn/measure.py                # all variants
    learn/measure.py 1143- .rs      # only files whose name contains one of these
    learn/measure.py --test         # only build and test
"""
import json
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import run  # noqa: E402

RUNS = 5
LANG = {Path(run.LANGS[l][1]).suffix: l for l in run.LANGS}


def net_ms(proc, cases):
    return [max(float(cases), t - cases * run.timer_ns(proc.err)) / 1e6 for t in run.solve_ns(proc.err)]


def build(lang, pdir, file, bdir, sig, spec, work):
    """Build and test one solution file, return its command."""
    run.source = lambda *_: file
    cmd = run.build(lang, pdir, bdir, sig, "flags")
    tests = spec.tests(random.Random(1))
    run.write_input(work / "tests.in", 1, tests)
    p = run.execute(cmd, work / "tests.in")
    fails = run.verify(run.checker(spec), tests, p.out) if p.rc == 0 else [f"exit code {p.rc}: {p.err[-500:]}"]
    if fails:
        raise RuntimeError(f"{file.name}: {fails[0]}")
    return cmd


def result(procs, cases):
    reps = [net_ms(p, cases) for p in procs]
    runs = [statistics.median(r) for r in reps]
    return {"solve_ms": statistics.median(runs),
            "samples": {"solve_ms": [round(x, 6) for x in runs], "rep_ms": [[round(x, 6) for x in r] for r in reps]}}


def main():
    args = [a for a in sys.argv[1:] if a != "--test"]
    out = HERE / "variants.json"
    results = json.loads(out.read_text()) if out.exists() else {}
    normal = run.source
    run.memtime()
    for file in sorted((HERE / "variants").iterdir()):
        if args and not any(a in file.name for a in args):
            continue
        nr, lang = file.name.split("-")[0], LANG[file.suffix]
        pdir = next(d for d in (run.ROOT / "problems").iterdir() if d.name.startswith(nr.zfill(4) + "-"))
        spec = run.load_spec(pdir)
        sig = run.gen.parse_signature(spec.SIGNATURE)
        work = run.BUILD / "learn" / file.name
        work.mkdir(parents=True, exist_ok=True)
        cmds = {"before": build(lang, pdir, normal(lang, pdir, "base"), work / "before", sig, spec, work),
                "after": build(lang, pdir, file, work / "after", sig, spec, work)}
        print(f"{file.name:<24} tests ok", end="", flush=True)
        if "--test" in sys.argv:
            print()
            continue
        cases = spec.bench(random.Random(2))
        run.write_input(work / "bench.in", 5, cases)
        procs = {"before": [], "after": []}
        for _ in range(RUNS):
            for side, cmd in cmds.items():
                p = run.timed(cmd, work / "bench.in", True)
                fails = run.verify(run.checker(spec), cases, p.out)
                if fails:
                    raise RuntimeError(f"{file.name} ({side}): {fails[0]}")
                procs[side].append(p)
        res = {side: result(ps, len(cases)) for side, ps in procs.items()}
        results[file.name] = {"problem": pdir.name, "lang": lang, **res}
        out.write_text(json.dumps(results, indent=1) + "\n")
        print(f"  {res['before']['solve_ms']:9.3f} -> {res['after']['solve_ms']:9.3f} ms"
              f"  x{res['before']['solve_ms'] / res['after']['solve_ms']:.2f}", flush=True)


if __name__ == "__main__":
    main()
