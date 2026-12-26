#!/usr/bin/env python3
"""Build dashboard/index.html: a self-contained page with all solutions and benchmark results.

Reads problems/<dir>/ (spec.py + solution files) and results/<dir>.json, embeds everything
(data, CSS, JS) into one HTML file that works from file://.

    ./dashboard.py            # write dashboard/index.html
    ./dashboard.py --open     # ... and open it in the browser
"""
import argparse
import ast
import json
import re
import sys
import webbrowser
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "dashboard" / "assets"

LANGS = [
    ("python", "Python3", "solution.py"),
    ("rust", "Rust", "solution.rs"),
    ("c", "C", "solution.c"),
    ("cpp", "C++", "solution.cpp"),
    ("csharp", "C#", "Solution.cs"),
    ("java", "Java", "Solution.java"),
    ("go", "Go", "solution.go"),
    ("js", "JavaScript", "solution.js"),
    ("ts", "TypeScript", "solution.ts"),
]

HEAD_RE = re.compile(r"^\s*(\d+)\.\s*(.*?)\s*(?:\((Easy|Medium|Hard)\))?\s*(?:[-–]\s*(https?://\S+))?\s*$")


def read_spec(path):
    """Docstring header, TITLE and SIGNATURE from spec.py without importing it."""
    info = {}
    try:
        src = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return info
    try:
        tree = ast.parse(src)
        doc = ast.get_docstring(tree) or ""
        for node in tree.body:
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                for t in node.targets:
                    if isinstance(t, ast.Name) and t.id in ("TITLE", "SIGNATURE"):
                        info[t.id.lower()] = node.value.value
    except SyntaxError:
        # spec.py may be mid-edit; fall back to regex
        m = re.match(r'\s*(?:"""|\'\'\')(.*?)(?:"""|\'\'\')', src, re.S)
        doc = m.group(1) if m else ""
        for key in ("TITLE", "SIGNATURE"):
            m = re.search(rf'^{key}\s*=\s*["\'](.*?)["\']\s*$', src, re.M)
            if m:
                info[key.lower()] = m.group(1)
    first = doc.strip().splitlines()[0] if doc.strip() else ""
    m = HEAD_RE.match(first)
    if m:
        info["num"] = int(m.group(1))
        info["name"] = m.group(2)
        info["difficulty"] = m.group(3)
        info["url"] = m.group(4)
    return info


def read_result(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"warning: skipping {path.relative_to(ROOT)}: {e}", file=sys.stderr)
        return None


def read_tracks(pid):
    """Results of the tracks "flags" and "tuned" (see run.py), tuned solutions and their @algo notes."""
    tracks = {}
    for track in ("flags", "tuned"):
        path = ROOT / "results" / track / f"{pid}.json"
        if path.is_file():
            tracks[track] = {"result": read_result(path)}
    if "tuned" in tracks:
        src = {k: (ROOT / "problems" / pid / "tuned" / f) for k, _, f in LANGS}
        src = {k: f.read_text(encoding="utf-8", errors="replace") for k, f in src.items() if f.is_file()}
        notes = {k: m.group(1) for k, s in src.items() if (m := re.search(r"^(?://|#) @algo (.+)$", s, re.M))}
        tracks["tuned"].update(sources=src, notes=notes)
    return tracks


def collect():
    pdir, rdir = ROOT / "problems", ROOT / "results"
    ids = {p.name for p in pdir.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))} if pdir.is_dir() else set()
    results = {p.stem: read_result(p) for p in sorted(rdir.glob("*.json"))} if rdir.is_dir() else {}
    ids |= {k for k, v in results.items() if v is not None}
    problems = []
    for pid in sorted(ids):
        d = pdir / pid
        spec = read_spec(d / "spec.py")
        result = results.get(pid)
        sources = {}
        for key, _, fname in LANGS:
            f = d / fname
            if f.is_file():
                sources[key] = f.read_text(encoding="utf-8", errors="replace")
        m = re.match(r"(\d+)-(.*)", pid)
        num = spec.get("num") or (int(m.group(1)) if m else None)
        name = spec.get("name") or (m.group(2).replace("-", " ").title() if m else pid)
        title = spec.get("title") or (result or {}).get("title") or (f"{num}. {name}" if num else name)
        slug = m.group(2) if m else pid
        problems.append({
            "id": pid,
            "num": num,
            "title": title,
            "name": name,
            "difficulty": spec.get("difficulty"),
            "url": spec.get("url") or f"https://leetcode.com/problems/{slug}/",
            "signature": (result or {}).get("signature") or spec.get("signature"),
            "sources": sources,
            "result": result,
            "tracks": read_tracks(pid),
        })
    return {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "langs": [{"key": k, "name": n, "file": f} for k, n, f in LANGS],
        "problems": problems,
    }


def build(data):
    template = (ASSETS / "template.html").read_text(encoding="utf-8")
    css = (ASSETS / "style.css").read_text(encoding="utf-8")
    js = "".join((ASSETS / f).read_text(encoding="utf-8") for f in ("highlight.js", "app.js"))
    if "</script" in js.lower() or "</style" in css.lower():
        sys.exit("error: app.js/style.css must not contain a closing </script> or </style> tag")
    # "<" only occurs inside JSON strings, so < keeps it valid and </script> harmless
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    parts = {"/*__CSS__*/": css, "/*__JS__*/": js, "__DATA__": payload}
    # single pass, so inserted content is never re-scanned for placeholders
    return re.sub("|".join(map(re.escape, parts)), lambda m: parts[m.group(0)], template)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--out", default=str(ROOT / "dashboard" / "index.html"), help="output file")
    ap.add_argument("--open", action="store_true", help="open the result in the default browser")
    args = ap.parse_args()
    data = collect()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(data), encoding="utf-8")
    n_res = sum(1 for p in data["problems"] if p["result"])
    print(f"{out}: {len(data['problems'])} problems, {n_res} with results")
    if args.open:
        webbrowser.open(out.resolve().as_uri())


if __name__ == "__main__":
    main()
