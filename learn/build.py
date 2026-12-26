#!/usr/bin/env python3
"""Build dashboard/learn.html: the learning module, one self-contained page.

Texts and animations are in lessons.js, the page itself in learn.js and learn.css. The code shown (normal
solution, tuned solution or learn/variants/) and all numbers (results/, learn/variants.json) are read from the
repository, so the page always matches the measurements.
"""
import difflib
import json
import math
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
import dashboard  # noqa: E402

FILES = {k: f for k, _, f in dashboard.LANGS}
NAMES = {k: n for k, n, _ in dashboard.LANGS}
SHOWN = ["c", "go", "rust", "csharp", "js", "python"]
DIRS = {int(d.name[:4]): d for d in (ROOT / "problems").iterdir() if d.name[:4].isdigit()}
TITLES = {n: dashboard.read_spec(d / "spec.py")["title"] for n, d in DIRS.items()}

# lesson -> [(problem, languages, change)]; change: "tuned" or a file name part of learn/variants/
LEVERS = {
    "skip": [(11, SHOWN, "skip")],
    "math": [(62, SHOWN, "tuned")],
    "count": [(215, SHOWN, "count")],
    "table": [(347, SHOWN, "table")],
    "bitset": [(416, SHOWN, "bitset")],
    "bitparallel": [(1143, SHOWN, "tuned")],
    "contiguous": [(234, SHOWN, "tuned")],
    "tree": [(543, SHOWN, "tuned")],
    "block": [(78, SHOWN, "tuned")],
    "cache": [(287, SHOWN, "tuned")],
    "branch": [(20, SHOWN[:5], "tuned")],
    "ilp": [(64, SHOWN, "tuned")],
    "simd": [(136, ["go", "csharp", "c", "rust"], "tuned")],
    "builtins": [(n, ["python"], "tuned") for n in (46, 78, 234, 2, 23, 22, 41, 75)],
    "special": [(1, ["rust"], "hasher"), (128, ["rust"], "hasher"), (1143, ["js"], "codes"), (739, ["csharp"], "array"), (139, ["csharp"], "slice")],
    "myths": [(1143, ["csharp"], "stackalloc"), (322, ["csharp"], "stackalloc"), (322, ["js"], "typed"),
              (1143, ["js"], "typed"), (739, ["csharp", "go", "rust"], "capacity")],
}
# the same idea in other tuned solutions
ALSO = {
    "skip": [3, 121], "count": [75, 295, 56], "table": [560, 146, 15], "bitset": [322, 139, 994, 79, 51],
    "bitparallel": [72, 10], "contiguous": [148, 2], "tree": [124, 230, 104, 98, 199, 94, 437],
    "block": [46, 17, 22, 131, 39, 118], "cache": [41, 208], "branch": [300, 32, 739, 152], "ilp": [238, 42],
    "simd": [53, 239, 169, 121],
}


def results(track, nr):
    path = ROOT / "results" / ("" if track == "base" else track) / f"{DIRS[nr].name}.json"
    return json.loads(path.read_text())["results"] if path.exists() else {}


def clean(code):
    """Without the lines and functions that only serve the harness, and without LeetCode's JSDoc block."""
    code = re.sub(r"^(//|#) @(algo|in|out).*\n", "", code, flags=re.M)
    code = re.sub(r"^/\*\*\n( \*[^\n]*\n)+? \*/\n", "", code, flags=re.M)
    code = re.sub(r"\n+(static int\*\* toLists|function toLists|func toLists)\b.*\Z", "\n", code, flags=re.S)
    code = re.sub(r"\n+    public static int\[\]\[\] ToLists\b.*?;\n(?=\})", "\n", code, flags=re.S)
    code = re.sub(r"^fn to_lists\b.*?^\}\n\n", "", code, flags=re.S | re.M)
    return re.sub(r"\n{3,}", "\n\n", code).strip("\n") + "\n"


def is_code(line):
    return bool(line.strip()) and not re.match(r"\s*(//|#(?!include|define)|/\*|\*)", line)


def compare(before, after):
    """Aligned lines for the side-by-side view and the number of code lines that are written new and dropped."""
    a, b = before.splitlines(), after.splitlines()
    rows, new, gone = [], 0, 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [x.strip() for x in a], [x.strip() for x in b], False).get_opcodes():
        for k in range(max(i2 - i1, j2 - j1)):
            rows.append([i1 + k if i1 + k < i2 else -1, j1 + k if j1 + k < j2 else -1, int(tag != "equal")])
        if tag != "equal":
            new += sum(map(is_code, b[j1:j2]))
            gone += sum(map(is_code, a[i1:i2]))
    return {"rows": rows, "changed": new, "gone": gone, "linesBefore": sum(map(is_code, a)), "linesAfter": sum(map(is_code, b))}


def gain(before, after):
    """Speedup with the range that the separate runs allow."""
    runs = [r.get("samples", {}).get("solve_ms") or [r["solve_ms"]] for r in (before, after)]
    return {"before": before["solve_ms"], "after": after["solve_ms"], "gain": before["solve_ms"] / after["solve_ms"],
            "lo": min(runs[0]) / max(runs[1]), "hi": max(runs[0]) / min(runs[1])}


def item(nr, lang, change, variants):
    before = (DIRS[nr] / FILES[lang]).read_text()
    if change == "tuned":
        after = (DIRS[nr] / "tuned" / FILES[lang]).read_text()
        a, b = results("flags", nr).get(lang), results("tuned", nr).get(lang)
    else:
        name = f"{nr}-{change}{Path(FILES[lang]).suffix}"
        after = (HERE / "variants" / name).read_text()
        a, b = (variants.get(name, {}).get(k) for k in ("before", "after"))
    before, after = clean(before), clean(after)
    numbers = gain(a, b) if a and b and "solve_ms" in a and "solve_ms" in b else None
    return {"nr": nr, "problem": DIRS[nr].name, "title": TITLES[nr], "lang": lang, "change": change,
            "codeBefore": before, "codeAfter": after, **compare(before, after), "time": numbers}


def flags():
    """Geometric mean of the speedup by options only, over all problems, with the range over the runs."""
    out = []
    for lang in SHOWN:
        pairs = [(results("base", n).get(lang, {}), results("flags", n).get(lang, {}), n) for n in sorted(DIRS)]
        pairs = [p for p in pairs if "solve_ms" in p[0] and "solve_ms" in p[1]]
        if not pairs or lang == "js":  # no useful option found
            continue

        def geo(run):
            def ms(r):
                s = r.get("samples", {}).get("solve_ms", [])
                return s[run] if run is not None and run < len(s) else r["solve_ms"]
            return math.exp(statistics.mean(math.log(ms(a) / ms(b)) for a, b, _ in pairs))
        runs = [geo(i) for i in range(5)]
        out.append({"lang": lang, "gain": geo(None), "lo": min(runs), "hi": max(runs), "problems": len(pairs),
                    "each": sorted([round(g[k], 3) for k in ("gain", "lo", "hi")] + [n] for a, b, n in pairs for g in [gain(a, b)])})
    return out


def also(nr):
    a, b = results("flags", nr), results("tuned", nr)
    gains = [a[l]["solve_ms"] / b[l]["solve_ms"] for l in SHOWN if "solve_ms" in a.get(l, {}) and "solve_ms" in b.get(l, {})]
    return {"nr": nr, "problem": DIRS[nr].name, "title": TITLES[nr], "lo": min(gains), "hi": max(gains)} if gains else None


def main():
    path = HERE / "variants.json"
    variants = json.loads(path.read_text()) if path.exists() else {}
    data = {
        "langs": {k: NAMES[k] for k in SHOWN},
        "levers": {k: [item(nr, l, change, variants) for nr, ls, change in v for l in ls] for k, v in LEVERS.items()},
        "also": {k: [x for n in v if (x := also(n))] for k, v in ALSO.items()},
        "flags": flags(),
        "problems": {n: d.name for n, d in DIRS.items()},
    }
    css = (dashboard.ASSETS / "style.css").read_text() + (HERE / "learn.css").read_text()
    js = "".join(f.read_text() for f in (dashboard.ASSETS / "highlight.js", HERE / "anim.js", HERE / "lessons.js", HERE / "learn.js"))
    if "</script" in js.lower() or "</style" in css.lower():
        sys.exit("error: a source file contains a closing </script> or </style> tag")
    parts = {"/*__CSS__*/": css, "/*__JS__*/": js, "__DATA__": json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")}
    page = re.sub("|".join(map(re.escape, parts)), lambda m: parts[m.group(0)], (HERE / "template.html").read_text())
    out = ROOT / "dashboard" / "learn.html"
    out.write_text(page)
    print(f"{out}: {sum(map(len, data['levers'].values()))} examples in {len(LEVERS)} lessons")


if __name__ == "__main__":
    main()
