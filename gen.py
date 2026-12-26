#!/usr/bin/env python3
"""Harness generator: LeetCode-style signature -> per-language harness code and solution stubs.

Signature syntax (spec.py: SIGNATURE):
    twoSum(nums: int[], target: int) -> int[]
    rotate(mut matrix: int[][]) -> void                # output = matrix after the call
    removeElement(mut nums: int[], val: int) -> int    # output = [return value, nums]
Types: int long double bool string char ListNode TreeNode, T[] and list<T>, nestable.
list<T> only differs from T[] in C# (IList<T>) and Java (List<T>, boxed), as on LeetCode. C supports nesting depth <= 2.

Node types for problems about identity (only as a whole parameter/result, not nested):
    SharedList  plain list that other parameters may join; ListNode everywhere except Rust
    CycleList   [values, pos]: the tail links back to node pos (-1: no cycle)
    JoinList    [values, k]: own nodes followed by node k of the first parameter (-1: not joined)
    RandomList  [[val, random index or null], ...]: class Node; as result it must be a deep copy of the first parameter
    TreeRef     value of a node in the first parameter's tree (unique values)
    ListIndex   result: index of the returned node in the first parameter, -1 = null
    TreeVal     result: value of the returned node, which has to be a node of the first parameter
Rust's Box lists cannot be shared, so these list types use Option<Rc<RefCell<Node>>> there.

Design problems (cases are LeetCode's two lines: operation names, argument lists; scalars only):
    class MinStack() { push(val: int) -> void; pop() -> void; top() -> int; getMin() -> int }

Usage:
    ./gen.py new 0020-valid-parentheses "isValid(s: string) -> bool" [--title "20. Valid Parentheses"] [--difficulty Easy]
    ./gen.py selftest [--lang c,rust] [--jobs 4]   # echo round-trip of every type in every language
"""
import argparse
import json
import os
import random
import re
import shutil
import sys
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIB = ROOT / "lib"

LANGS = {
    "python": ("Python3", "solution.py"),
    "rust": ("Rust", "solution.rs"),
    "c": ("C", "solution.c"),
    "cpp": ("C++", "solution.cpp"),
    "csharp": ("C#", "Solution.cs"),
    "java": ("Java", "Solution.java"),
    "go": ("Go", "solution.go"),
    "js": ("JavaScript", "solution.js"),
    "ts": ("TypeScript", "solution.ts"),
}

SCALARS = ("int", "long", "double", "bool", "string", "char")
NODES = ("ListNode", "TreeNode")
SHARED = ("SharedList", "CycleList", "JoinList")  # plain ListNode parameters except in Rust
LINKED = ("JoinList", "TreeRef")  # loaded relative to the first parameter
CHECKED = ("ListIndex", "TreeVal", "RandomList")  # results printed relative to the first parameter
SPECIAL = SHARED + ("RandomList", "TreeRef", "ListIndex", "TreeVal")


# ---------------------------------------------------------------- signature model

@dataclass(frozen=True)
class Type:
    kind: str  # scalar, node, "void", "array" (T[]) or "list" (list<T>)
    elem: "Type | None" = None

    def __str__(self):
        if self.kind == "array":
            return f"{self.elem}[]"
        if self.kind == "list":
            return f"list<{self.elem}>"
        return self.kind

    @property
    def depth(self):
        return 0 if self.elem is None else 1 + self.elem.depth

    @property
    def base(self):
        return self if self.elem is None else self.elem.base

    def uses(self, kind):
        return self.kind == kind or (self.elem is not None and self.elem.uses(kind))


@dataclass(frozen=True)
class Param:
    name: str
    type: Type
    mut: bool = False


@dataclass(frozen=True)
class Signature:
    name: str
    params: tuple
    ret: Type

    @property
    def mut(self):
        """Index of the in-place output parameter, or None."""
        return next((i for i, p in enumerate(self.params) if p.mut), None)

    @property
    def void(self):
        return self.ret.kind == "void"

    def uses(self, kind):
        return self.ret.uses(kind) or any(p.type.uses(kind) for p in self.params)

    @property
    def linked(self):
        return any(p.type.kind in LINKED for p in self.params)

    @property
    def checked(self):
        return self.ret.kind in CHECKED


@dataclass(frozen=True)
class ClassSignature:
    name: str
    params: tuple  # of the constructor
    methods: tuple  # of Signature

    def uses(self, kind):
        return False  # scalars only

    @cached_property
    def calls(self):
        """Constructor and methods; the position is the operation code in the harness."""
        return (Signature(self.name, self.params, Type("void")),) + self.methods

    @property
    def fields(self):
        """Argument slots of a decoded call: name -> kind, shared by all operations."""
        return {f: p.type.kind for c in self.calls for f, p in zip(slots(c), c.params)}

    @property
    def results(self):
        """Kinds of return values."""
        return tuple(dict.fromkeys(m.ret.kind for m in self.methods if not m.void))


def slots(call):
    """Field names for the arguments of a call: int0, int1, string0, ..."""
    count, out = {}, []
    for p in call.params:
        n = count[p.type.kind] = count.get(p.type.kind, -1) + 1
        out.append(f"{p.type.kind}{n}")
    return out


def parse_type(s):
    s = s.strip()
    if s.endswith("[]"):
        return Type("array", parse_type(s[:-2]))
    m = re.fullmatch(r"list\s*<(.+)>", s)
    if m:
        return Type("list", parse_type(m.group(1)))
    if s in SCALARS or s in NODES or s in SPECIAL or s == "void":
        return Type(s)
    raise ValueError(f"unknown type {s!r}")


def _split_params(s):
    parts, depth, cur = [], 0, ""
    for ch in s:
        depth += (ch == "<") - (ch == ">")
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return parts


def _parse_call(s):
    m = re.fullmatch(r"\s*(\w+)\s*\((.*)\)\s*->\s*(.+?)\s*", s)
    if not m:
        raise ValueError(f"bad signature {s!r}")
    name, ps, rs = m.groups()
    params = []
    for part in _split_params(ps):
        pm = re.fullmatch(r"\s*(mut\s+)?(\w+)\s*:\s*(.+?)\s*", part)
        if not pm:
            raise ValueError(f"bad parameter {part!r} in {s!r}")
        params.append(Param(pm.group(2), parse_type(pm.group(3)), bool(pm.group(1))))
    return Signature(name, tuple(params), parse_type(rs))


def parse_class(s):
    m = re.fullmatch(r"\s*class\s+(\w+)\s*\((.*?)\)\s*\{(.*)\}\s*", s)
    if not m:
        raise ValueError(f"bad class signature {s!r}")
    name, ps, body = m.groups()
    ctor = _parse_call(f"{name}({ps}) -> void")
    sig = ClassSignature(name, ctor.params, tuple(_parse_call(x) for x in body.split(";") if x.strip()))
    for c in sig.calls:
        kinds = [p.type.kind for p in c.params] + ([] if c.void else [c.ret.kind])
        if any(k not in SCALARS for k in kinds) or any(p.mut for p in c.params):
            raise ValueError(f"class signatures support only scalar types: {s!r}")
    return sig


def _check_special(sig, s):
    kinds = [p.type.kind for p in sig.params]
    first = kinds[0] if kinds else None
    ok = {
        "JoinList": first == "SharedList",
        "ListIndex": first in ("SharedList", "CycleList"),
        "TreeRef": first == "TreeNode",
        "TreeVal": first == "TreeNode",
        "RandomList": first == "RandomList",
    }
    for k in kinds + [sig.ret.kind]:
        if not ok.get(k, True):
            raise ValueError(f"{k} does not fit the first parameter: {s!r}")
    if any(k in kinds for k in ("ListIndex", "TreeVal")) or sig.ret.kind in SHARED + ("TreeRef",):
        raise ValueError(f"ListIndex/TreeVal are results, the other special types parameters: {s!r}")
    if any(t.elem and t.base.kind in SPECIAL for t in [p.type for p in sig.params] + [sig.ret]):
        raise ValueError(f"special node types cannot be nested: {s!r}")
    if sig.mut is not None and any(sig.uses(k) for k in SPECIAL):
        raise ValueError(f"special node types cannot be combined with mut: {s!r}")


def parse_signature(s):
    if s.strip().startswith("class "):
        return parse_class(s)
    sig = _parse_call(s)
    params = sig.params
    _check_special(sig, s)
    if sum(p.mut for p in params) > 1:
        raise ValueError(f"at most one mut parameter: {s!r}")
    if sig.void and sig.mut is None:
        raise ValueError(f"void return needs a mut parameter as output: {s!r}")
    if any(p.type.uses("void") for p in params) or (sig.ret.uses("void") and not sig.void):
        raise ValueError(f"void only allowed as return type: {s!r}")
    return sig


class Hooks:
    """Directives in a tuned solution (problems/*/tuned/): its own types instead of LeetCode's.
        // @in nums []int32 = toInt32($)      parameter: type and conversion, $ = the standard value
        // @out string = toString($)          result: type and conversion back to the standard one
    Conversions run outside the timed call and must not do any of the solution's work.
    Every tuned solution describes its algorithm in "// @algo ...". Its number arrays are copied (copy)
    right before the call, so that they are in the cache no matter how the parser of the language works."""

    def __init__(self, sol, sig, copy="$"):
        self.args, self.out = {}, (None, "$")
        self.copy = copy if re.search(r"^(?://|#) @algo ", sol, re.M) else "$"
        for d, head, expr in re.findall(r"^(?://|#) @(in|out)\b *(.*?) *= (.+)$", sol, re.M):
            if d == "out":
                self.out = (head or None, expr)
            else:
                name, _, typ = head.partition(" ")
                self.args[name] = (typ or None, expr)
        unknown = set(self.args) - {p.name for p in sig.params}
        if unknown or self and (sig.mut is not None or sig.checked or sig.linked):
            raise ValueError(f"@in/@out: unknown parameter or not supported for this signature: {unknown or sig.name}")

    def __bool__(self):
        return bool(self.args) or self.out != (None, "$")

    def load(self, p, expr):
        if p.type.kind == "array" and p.type.elem.kind in ("int", "long", "double"):
            expr = self.copy.replace("$", expr)
        return self.args[p.name][1].replace("$", expr) if p.name in self.args else expr

    def type(self, p, std):
        return self.args.get(p.name, (None,))[0] or std

    def result(self, expr):
        return self.out[1].replace("$", expr)

    def ret(self, std):
        return self.out[0] or std


def snake(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", name).lower()


def pascal(name):
    return name[0].upper() + name[1:]


def _apply(conv, expr):
    return f"{conv}({expr})" if conv else expr


def _out_pair(sig, conv_ret, conv_arg, r0, r1):
    """Output expression for 'ret + mut' signatures: [return value, mutated arg]."""
    return f"[{_apply(conv_ret, r0)}, {_apply(conv_arg, r1)}]"


# ---------------------------------------------------------------- Python

def py_type(t):
    if t.kind in ("array", "list"):
        return f"List[{py_type(t.elem)}]"
    return {"int": "int", "long": "int", "double": "float", "bool": "bool", "string": "str", "char": "str",
            "ListNode": "Optional[ListNode]", "TreeNode": "Optional[TreeNode]", "void": "None",
            "SharedList": "Optional[ListNode]", "CycleList": "Optional[ListNode]", "JoinList": "Optional[ListNode]",
            "ListIndex": "Optional[ListNode]", "RandomList": "'Optional[Node]'",
            "TreeRef": "'TreeNode'", "TreeVal": "'TreeNode'"}[t.kind]


def _py_conv(t, node_fns):
    if t.kind in node_fns:
        return node_fns[t.kind]
    if t.elem:
        e = _py_conv(t.elem, node_fns)
        return f"lc.each({e})" if e else None
    return None


def py_in(t):
    return "float" if t.kind == "double" else _py_conv(t, {
        "ListNode": "lc.to_list", "TreeNode": "lc.to_tree", "SharedList": "lc.to_list", "CycleList": "lc.to_cycle",
        "RandomList": "lc.to_random"})


def py_out(t):
    return _py_conv(t, {"ListNode": "lc.from_list", "TreeNode": "lc.from_tree"})


PY_PRELUDE = """\
import sys
sys.path.insert(0, {lib!r})
from lc import {names}
from typing import *
from collections import *
from heapq import *
from bisect import *
from functools import *
from itertools import *
import collections, heapq, bisect, functools, itertools, math, string, re
"""


def _py_load(i, p):
    if p.type.kind in LINKED:
        return f"lc.{'to_join' if p.type.kind == 'JoinList' else 'find_node'}(json.loads(l[{i}]), a0)"
    return _apply(py_in(p.type), f"json.loads(l[{i}])")


def _py_main(sig, sol, tail):
    names = "ListNode, TreeNode" + (", Node" if sig.uses("RandomList") else "")
    return {"main.py": PY_PRELUDE.format(lib=str(LIB / "python"), names=names) + "\n" + sol.rstrip() + "\n" + tail}


def gen_python(sig, sol, src, bdir):
    n, h = len(sig.params), Hooks(sol, sig)
    loads = ", ".join(("a0 := " if i == 0 and sig.linked else "") + h.load(p, _py_load(i, p)) for i, p in enumerate(sig.params))
    loads += "," if n == 1 else ""
    call = f"Solution().{sig.name}(*a)"
    m = sig.mut
    if sig.checked:
        fn = {"ListIndex": "list_index", "TreeVal": "tree_val", "RandomList": "from_copy"}[sig.ret.kind]
        solve, out = f"({call}, a[0])", f"lc.{fn}(*r)"
    elif m is None:
        solve, out = call, _apply(py_out(sig.ret), h.result("r"))
    elif sig.void:
        solve, out = f"({call}, a[{m}])[1]", _apply(py_out(sig.params[m].type), "r")
    else:
        solve, out = f"({call}, a[{m}])", _out_pair(sig, py_out(sig.ret), py_out(sig.params[m].type), "r[0]", "r[1]")
    tail = f"""

# ---- generated harness ----
if __name__ == "__main__":
    import json
    import lc
    lc.run({n}, lambda l: ({loads}), lambda a: {solve}, lambda r: lc.dumps({out}))
"""
    return _py_main(sig, sol, tail)


def gen_python_class(sig, sol, src, bdir):
    voids = tuple(m.name for m in sig.methods if m.void)
    tail = f"""

# ---- generated harness ----
if __name__ == "__main__":
    import json
    import lc
    lc.run(2, lambda l: lc.load_calls({sig.name}, json.loads(l[0]), json.loads(l[1])),
           lambda a: lc.play({sig.name}, a), lambda r: lc.dumps(lc.call_results(r, {voids!r})))
"""
    return _py_main(sig, sol, tail)


def stub_python_class(sig):
    out = f"class {sig.name}:\n"
    for c in sig.calls:
        params = "".join(f", {p.name}: {py_type(p.type)}" for p in c.params)
        head = f"__init__(self{params})" if c is sig.calls[0] else f"{c.name}(self{params}) -> {py_type(c.ret)}"
        out += f"\n    def {head}:\n        pass\n"
    return out


def stub_python(sig, body=None):
    params = "".join(f", {p.name}: {py_type(p.type)}" for p in sig.params)
    return (f"class Solution:\n    def {sig.name}(self{params}) -> {py_type(sig.ret)}:\n"
            f"        {body or 'pass'}\n")


# ---------------------------------------------------------------- JavaScript / TypeScript

def _js_conv(t, node_fns):
    if t.kind in node_fns:
        return node_fns[t.kind]
    if t.elem:
        e = _js_conv(t.elem, node_fns)
        return f"__lc.each({e})" if e else None
    return None


def js_in(t):
    return _js_conv(t, {"ListNode": "__lc.toList", "TreeNode": "__lc.toTree", "SharedList": "__lc.toList",
                        "CycleList": "__lc.toCycle", "RandomList": "__lc.toRandom"})


def js_out(t):
    return _js_conv(t, {"ListNode": "__lc.fromList", "TreeNode": "__lc.fromTree"})


def _js_load(i, p):
    if p.type.kind in LINKED:
        return f"__lc.{'toJoin' if p.type.kind == 'JoinList' else 'findNode'}(JSON.parse(l[{i}]), a0)"
    return _apply(js_in(p.type), f"JSON.parse(l[{i}])")


def _js_parts(sig, h):
    n = len(sig.params)
    exprs = [h.load(p, _js_load(i, p)) for i, p in enumerate(sig.params)]
    loads = f"[{', '.join(exprs)}]"
    if sig.linked:
        loads = f"{{ const a0 = {exprs[0]}; return [{', '.join(['a0'] + exprs[1:])}]; }}"
    call = f"{sig.name}(...a)"
    m = sig.mut
    if sig.checked:
        fn = {"ListIndex": "listIndex", "TreeVal": "treeVal", "RandomList": "fromCopy"}[sig.ret.kind]
        solve, out = f"[{call}, a[0]]", f"__lc.{fn}(r[0], r[1])"
    elif m is None:
        solve, out = call, _apply(js_out(sig.ret), h.result("r"))
    elif sig.void:
        solve, out = f"{{ {call}; return a[{m}]; }}", _apply(js_out(sig.params[m].type), "r")
    else:
        solve, out = f"[{call}, a[{m}]]", _out_pair(sig, js_out(sig.ret), js_out(sig.params[m].type), "r[0]", "r[1]")
    return n, loads, solve, out


def _js_names(sig):
    return "ListNode, TreeNode" + (", _Node" if sig.uses("RandomList") else "")


def _js_head(sig):
    return f"const __lc = require({json.dumps(str(LIB / 'js' / 'lc.js'))});\nconst {{ {_js_names(sig)} }} = __lc;\n\n"


def gen_js(sig, sol, src, bdir):
    n, loads, solve, out = _js_parts(sig, Hooks(sol, sig))
    tail = (f"\n\n// ---- generated harness ----\n"
            f"__lc.run({n}, (l) => {loads}, (a) => {solve}, (r) => JSON.stringify({out}));\n")
    return {"main.js": _js_head(sig) + sol.rstrip() + tail}


def _js_class_run(sig, ts):
    table = "{ " + ", ".join(f"{c.name}: {i}" for i, c in enumerate(sig.calls)) + " }"

    def args(c, call):
        return ", ".join(f"{call}.a[{k}]" for k in range(len(c.params)))

    cases = "".join(f"            case {i}: {'' if c.void else 'out[i] = '}o.{c.name}({args(c, 'c')}); break;\n"
                    for i, c in enumerate(sig.calls) if i)
    return f"""

// ---- generated harness ----
__lc.run(2, (l{': string[]' if ts else ''}) => __lc.loadCalls(l, {table}), (calls) => {{
    const out{': any[]' if ts else ''} = new Array(calls.length).fill(null);
    const o = new {sig.name}({args(sig.calls[0], 'calls[0]')});
    for (let i = 1; i < calls.length; i++) {{
        const c = calls[i];
        switch (c.op) {{
{cases}        }}
    }}
    return out;
}}, (r) => JSON.stringify(r));
"""


def gen_js_class(sig, sol, src, bdir):
    return {"main.js": _js_head(sig) + sol.rstrip() + _js_class_run(sig, ts=False)}


def ts_type(t):
    if t.kind in ("array", "list"):
        e = ts_type(t.elem)
        return f"({e})[]" if "|" in e else f"{e}[]"
    return {"int": "number", "long": "number", "double": "number", "bool": "boolean", "string": "string",
            "char": "string", "ListNode": "ListNode | null", "TreeNode": "TreeNode | null", "void": "void",
            "SharedList": "ListNode | null", "CycleList": "ListNode | null", "JoinList": "ListNode | null",
            "ListIndex": "ListNode | null", "RandomList": "_Node | null",
            "TreeRef": "TreeNode | null", "TreeVal": "TreeNode | null"}[t.kind]


def _ts_head(sig, bdir):
    rel = os.path.relpath(LIB / "ts" / "lc", bdir)
    return f'import * as __lc from "{rel}";\nimport {{ {_js_names(sig)} }} from "{rel}";\n\n'


def gen_ts(sig, sol, src, bdir):
    h = Hooks(sol, sig)
    n, loads, solve, out = _js_parts(sig, h)
    tup = "[" + ", ".join(h.type(p, ts_type(p.type)) for p in sig.params) + "]"
    tail = (f"\n\n// ---- generated harness ----\n"
            f"__lc.run({n}, (l: string[]): {tup} => {loads}, (a: {tup}) => {solve}, (r) => JSON.stringify({out}));\n")
    return {"main.ts": _ts_head(sig, bdir) + sol.rstrip() + tail}


def gen_ts_class(sig, sol, src, bdir):
    return {"main.ts": _ts_head(sig, bdir) + sol.rstrip() + _js_class_run(sig, ts=True)}


def jsdoc_type(t):
    if t.kind in ("array", "list"):
        return jsdoc_type(t.elem) + "[]"
    return {"int": "number", "long": "number", "double": "number", "bool": "boolean", "string": "string",
            "char": "character", "ListNode": "ListNode", "TreeNode": "TreeNode", "void": "void",
            "SharedList": "ListNode", "CycleList": "ListNode", "JoinList": "ListNode", "ListIndex": "ListNode",
            "RandomList": "_Node", "TreeRef": "TreeNode", "TreeVal": "TreeNode"}[t.kind]


def stub_js_class(sig):
    out = []
    for c in sig.calls:
        doc = "".join(f" * @param {{{jsdoc_type(p.type)}}} {p.name}\n" for p in c.params)
        doc += "" if c is sig.calls[0] else f" * @return {{{jsdoc_type(c.ret)}}}\n"
        head = f"var {sig.name}" if c is sig.calls[0] else f"{sig.name}.prototype.{c.name}"
        out.append(f"/**\n{doc} */\n{head} = function({', '.join(p.name for p in c.params)}) {{\n    \n}};\n")
    return "\n".join(out)


def stub_ts_class(sig):
    out = f"class {sig.name} {{\n"
    for c in sig.calls:
        params = ", ".join(f"{p.name}: {ts_type(p.type)}" for p in c.params)
        head = f"constructor({params})" if c is sig.calls[0] else f"{c.name}({params}): {ts_type(c.ret)}"
        out += ("" if c is sig.calls[0] else "\n") + f"    {head} {{\n        \n    }}\n"
    return out + "}\n"


def stub_js(sig, body=None):
    doc = "".join(f" * @param {{{jsdoc_type(p.type)}}} {p.name}\n" for p in sig.params)
    ret = " * @return {void} Do not return anything, modify it in-place instead.\n" if sig.void \
        else f" * @return {{{jsdoc_type(sig.ret)}}}\n"
    names = ", ".join(p.name for p in sig.params)
    return f"/**\n{doc}{ret} */\nvar {sig.name} = function({names}) {{\n    {body or ''}\n}};\n"


def stub_ts(sig, body=None):
    params = ", ".join(f"{p.name}: {ts_type(p.type)}" for p in sig.params)
    return f"function {sig.name}({params}): {ts_type(sig.ret)} {{\n    {body or ''}\n}};\n"


# ---------------------------------------------------------------- Go

def go_type(t):
    if t.kind in ("array", "list"):
        return "[]" + go_type(t.elem)
    return {"int": "int", "long": "int64", "double": "float64", "bool": "bool", "string": "string", "char": "byte",
            "ListNode": "*ListNode", "TreeNode": "*TreeNode", "SharedList": "*ListNode", "CycleList": "*ListNode",
            "JoinList": "*ListNode", "ListIndex": "*ListNode", "RandomList": "*Node", "TreeRef": "*TreeNode",
            "TreeVal": "*TreeNode"}[t.kind]


def go_in(t):
    if t.elem:
        return f"lcSlice({go_in(t.elem)})"
    return {"int": "lcInt", "long": "lcInt64", "double": "lcFloat", "bool": "lcBool", "string": "lcString",
            "char": "lcByte", "ListNode": "lcList", "TreeNode": "lcTree", "SharedList": "lcList",
            "CycleList": "lcCycle", "RandomList": "lcRandom"}[t.kind]


def _go_load(i, p):
    if p.type.kind in LINKED:
        return f"{'lcJoin' if p.type.kind == 'JoinList' else 'lcFindNode'}(lcParse(l[{i}]), a0)"
    return f"{go_in(p.type)}(lcParse(l[{i}]))"


def _go_files(sig, sol, main):
    solution = sol if re.match(r"\s*(//.*\n\s*)*package\s", sol) else "package main\n\n" + sol
    lib = (LIB / "go" / "lc.go").read_text()
    if sig.uses("RandomList"):
        lib += "\n" + (LIB / "go" / "random.go.in").read_text()
    return {"solution.go": solution, "main.go": main, "lc.go": lib}


def gen_go(sig, sol, src, bdir):
    n, h = len(sig.params), Hooks(sol, sig)
    fields = "\n".join(f"\tp{i} {h.type(p, go_type(p.type))}" for i, p in enumerate(sig.params))
    exprs = [h.load(p, _go_load(i, p)) for i, p in enumerate(sig.params)]
    first = ""
    if sig.linked:
        first, exprs[0] = f"a0 := {exprs[0]}; ", "a0"
    loads = ", ".join(exprs)
    call = f"{sig.name}({', '.join(f'a.p{i}' for i in range(n))})"
    m = sig.mut
    out = f"lcJSON({h.result('r')})"
    if sig.checked:
        rt = "[2]" + go_type(sig.ret)
        body = f"return {rt}{{{call}, a.p0}}"
        out = {"ListIndex": "lcListIndex", "TreeVal": "lcTreeVal", "RandomList": "lcCopy"}[sig.ret.kind] + "(r[0], r[1])"
    elif m is None:
        rt, body = h.ret(go_type(sig.ret)), f"return {call}"
    elif sig.void:
        rt, body = go_type(sig.params[m].type), f"{call}; return a.p{m}"
    else:
        rt, body = "[2]any", f"r := {call}; return [2]any{{r, a.p{m}}}"
    main = f"""package main

type lcArgs struct {{
{fields}
}}

func main() {{
	lcRun({n},
		func(l []string) lcArgs {{ {first}return lcArgs{{{loads}}} }},
		func(a lcArgs) {rt} {{ {body} }},
		func(r {rt}) string {{ return {out} }})
}}
"""
    return _go_files(sig, sol, main)


def gen_go_class(sig, sol, src, bdir):
    fields = [f"\t{f} {go_type(Type(k))}" for f, k in sig.fields.items()]
    fields += [f"\tr_{k} {go_type(Type(k))}" for k in sig.results]
    load = solve = out = ""
    for i, c in enumerate(sig.calls):
        sl = slots(c)
        sets = "".join(f"\n\t\t\tp.skip()\n\t\t\tc.{f} = {go_in(q.type)}(p)" for f, q in zip(sl, c.params))
        load += f'\n\t\tcase "{c.name}":\n\t\t\tc.op = {i}{sets}'
        if i:
            ret = "" if c.void else f"c.r_{c.ret.kind} = "
            solve += f"\n\t\tcase {i}:\n\t\t\t{ret}o.{pascal(c.name)}({', '.join('c.' + f for f in sl)})"
        if not c.void:
            out += f"\n\t\tcase {i}:\n\t\t\tout[i] = lcJSON(c.r_{c.ret.kind})"
    ctor = ", ".join(f"calls[0].{f}" for f in slots(sig.calls[0]))
    main = f"""package main

type lcCall struct {{
	op int
{chr(10).join(fields)}
}}

func lcLoadCalls(l []string) []lcCall {{
	ops, p := lcSlice(lcString)(lcParse(l[0])), lcParse(l[1])
	calls := make([]lcCall, len(ops))
	for i, op := range ops {{
		c := &calls[i]
		switch op {{{load}
		default:
			panic("unknown operation " + op)
		}}
	}}
	return calls
}}

func lcPlay(calls []lcCall) []lcCall {{
	o := Constructor({ctor})
	for i := 1; i < len(calls); i++ {{
		c := &calls[i]
		switch c.op {{{solve}
		}}
	}}
	return calls
}}

func main() {{
	lcRun(2, lcLoadCalls, lcPlay, func(calls []lcCall) string {{
		out := make([]string, len(calls))
		for i, c := range calls {{
			out[i] = "null"
			switch c.op {{{out}
			}}
		}}
		return lcArray(out)
	}})
}}
"""
    return _go_files(sig, sol, main)


def stub_go_class(sig):
    out = f"type {sig.name} struct {{\n\n}}\n"
    for c in sig.calls:
        params = ", ".join(f"{p.name} {go_type(p.type)}" for p in c.params)
        if c is sig.calls[0]:
            out += f"\nfunc Constructor({params}) {sig.name} {{\n\n}}\n"
        else:
            ret = "" if c.void else " " + go_type(c.ret)
            out += f"\nfunc (this *{sig.name}) {pascal(c.name)}({params}){ret} {{\n\n}}\n"
    return out


def stub_go(sig, body=None):
    params = ", ".join(f"{p.name} {go_type(p.type)}" for p in sig.params)
    ret = "" if sig.void else " " + go_type(sig.ret)
    return f"func {sig.name}({params}){ret} {{\n\t{body or ''}\n}}\n"


# ---------------------------------------------------------------- C#

def cs_type(t):
    if t.kind == "array":
        return cs_type(t.elem) + "[]"
    if t.kind == "list":
        return f"IList<{cs_type(t.elem)}>"
    return {"int": "int", "long": "long", "double": "double", "bool": "bool", "string": "string", "char": "char",
            "ListNode": "ListNode", "TreeNode": "TreeNode", "void": "void", "SharedList": "ListNode",
            "CycleList": "ListNode", "JoinList": "ListNode", "ListIndex": "ListNode", "RandomList": "Node",
            "TreeRef": "TreeNode", "TreeVal": "TreeNode"}[t.kind]


CSPROJ = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net11.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>disable</Nullable>
    <LangVersion>latest</LangVersion>
    <InvariantGlobalization>true</InvariantGlobalization>
    <AssemblyName>main</AssemblyName>
    <EnableDefaultCompileItems>false</EnableDefaultCompileItems>
    <NoWarn>CS8981;CS0168;CS0219</NoWarn>{extra}
  </PropertyGroup>
  <ItemGroup>
    <Compile Include="{src}" />
    <Compile Include="Harness.cs" />
    <Compile Include="{lib}" />
  </ItemGroup>
</Project>
"""


def _cs_load(i, p):
    k = p.type.kind
    if k in LINKED:
        return f"Lc.{'LoadJoin' if k == 'JoinList' else 'FindNode'}(l[{i}], a0)"
    if k in ("CycleList", "RandomList"):
        return f"Lc.Load{'Cycle' if k == 'CycleList' else 'Random'}(l[{i}])"
    return f"Lc.Load<{cs_type(p.type)}>(l[{i}])"


def _cs_files(sig, src, harness):
    # class Node only where needed: solutions of other problems may define their own
    extra = "\n    <DefineConstants>$(DefineConstants);LC_RANDOM_LIST</DefineConstants>" if sig.uses("RandomList") else ""
    if re.search(r"\bunsafe\b", src.read_text()):
        extra += "\n    <AllowUnsafeBlocks>true</AllowUnsafeBlocks>"
    return {"Harness.cs": harness, "main.csproj": CSPROJ.format(src=src, lib=LIB / "csharp" / "Lc.cs", extra=extra)}


def gen_csharp(sig, sol, src, bdir):
    n, h = len(sig.params), Hooks(sol, sig, "$.ToArray()")
    loads = [h.load(p, _cs_load(i, p)) for i, p in enumerate(sig.params)]
    first = ""
    if sig.linked:
        first, loads[0] = f"var a0 = {loads[0]}; ", "a0"
    tup = f"ValueTuple.Create({loads[0]})" if n == 1 else "(" + ", ".join(loads) + ")"
    call = f"new Solution().{pascal(sig.name)}({', '.join(f'a.Item{i + 1}' for i in range(n))})"
    if first:
        tup = f"{{ {first}return {tup}; }}"
    m = sig.mut
    out = f"Lc.Dump({h.result('r')})"
    if sig.checked:
        fn = {"ListIndex": "ListIndex", "TreeVal": "TreeVal", "RandomList": "DumpCopy"}[sig.ret.kind]
        solve, out = f"({call}, a.Item1)", f"Lc.{fn}(r.Item1, r.Item2)"
    elif m is None:
        solve = call
    elif sig.void:
        solve = f"{{ {call}; return a.Item{m + 1}; }}"
    else:
        solve = f"{{ var r = {call}; return new object[] {{ r, a.Item{m + 1} }}; }}"
    harness = f"""global using System.Text;

public static class Program
{{
    public static void Main() => Lc.Run({n},
        l => {tup},
        a => {solve},
        r => {out});
}}
"""
    return _cs_files(sig, src, harness)


def gen_csharp_class(sig, sol, src, bdir):
    get = {"int": "GetInt32()", "long": "GetInt64()", "double": "GetDouble()", "bool": "GetBoolean()",
           "string": "GetString()", "char": "GetString()[0]"}
    fields = "\n".join([f"    public {k} {f};" for f, k in sig.fields.items()]
                       + [f"    public {k} r_{k};" for k in sig.results])
    load = solve = out = ""
    for i, c in enumerate(sig.calls):
        sl = slots(c)
        sets = "".join(f" c.{f} = a[{k}].{get[p.type.kind]};" for k, (f, p) in enumerate(zip(sl, c.params)))
        load += f'\n                case "{c.name}": c.op = {i};{sets} break;'
        if i:
            ret = "" if c.void else f"c.r_{c.ret.kind} = "
            solve += f"\n                case {i}: {ret}o.{pascal(c.name)}({', '.join('c.' + f for f in sl)}); break;"
        if not c.void:
            out += f"{i} => Lc.Dump(c.r_{c.ret.kind}), "
    ctor = ", ".join(f"calls[0].{f}" for f in slots(sig.calls[0]))
    harness = f"""global using System.Text;

public struct LcCall
{{
    public int op;
{fields}
}}

public static class Program
{{
    static LcCall[] Parse(string[] l)
    {{
        var ops = Lc.Load<string[]>(l[0]);
        var calls = new LcCall[ops.Length];
        using var doc = System.Text.Json.JsonDocument.Parse(l[1]);
        int i = 0;
        foreach (var a in doc.RootElement.EnumerateArray())
        {{
            ref var c = ref calls[i];
            switch (ops[i++])
            {{{load}
                default: throw new InvalidOperationException("unknown operation " + ops[i - 1]);
            }}
        }}
        return calls;
    }}

    static LcCall[] Play(LcCall[] calls)
    {{
        var o = new {sig.name}({ctor});
        for (int i = 1; i < calls.Length; i++)
        {{
            ref var c = ref calls[i];
            switch (c.op)
            {{{solve}
            }}
        }}
        return calls;
    }}

    public static void Main() => Lc.Run(2, Parse, Play,
        calls => "[" + string.Join(",", calls.Select(c => c.op switch {{ {out}_ => "null" }})) + "]");
}}
"""
    return _cs_files(sig, src, harness)


def stub_csharp_class(sig):
    out = f"public class {sig.name} {{\n"
    for c in sig.calls:
        params = ", ".join(f"{cs_type(p.type)} {p.name}" for p in c.params)
        head = f"{sig.name}({params})" if c is sig.calls[0] else f"{cs_type(c.ret)} {pascal(c.name)}({params})"
        out += f"\n    public {head} {{\n        \n    }}\n"
    return out + "}\n"


def stub_csharp(sig, body=None):
    params = ", ".join(f"{cs_type(p.type)} {p.name}" for p in sig.params)
    return (f"public class Solution {{\n    public {cs_type(sig.ret)} {pascal(sig.name)}({params}) {{\n"
            f"        {body or ''}\n    }}\n}}\n")


# ---------------------------------------------------------------- Java

JAVA_BOXED = {"int": "Integer", "long": "Long", "double": "Double", "boolean": "Boolean", "char": "Character"}
JAVA_SCALARS = {"int": "int", "long": "long", "double": "double", "bool": "boolean", "string": "String", "char": "char"}


def java_type(t):
    if t.kind == "array":
        return java_type(t.elem) + "[]"
    if t.kind == "list":
        elem = java_type(t.elem)
        return f"List<{JAVA_BOXED.get(elem, elem)}>"
    if t.kind in JAVA_SCALARS or t.kind == "void":
        return JAVA_SCALARS.get(t.kind, "void")
    return {"RandomList": "Node", "TreeNode": "TreeNode", "TreeRef": "TreeNode",
            "TreeVal": "TreeNode"}.get(t.kind, "ListNode")


def java_in(t):
    """Function reading a value of this type from Lc.In."""
    if t.kind == "list":
        return f"p{t.depth} -> Lc.readList(p{t.depth}, {java_in(t.elem)})"
    if t.kind == "array" and t.elem.kind in JAVA_SCALARS and t.elem.kind != "string":
        return f"Lc::read{pascal(java_type(t.elem))}s"
    if t.kind == "array":
        make = re.sub(r"<.*>", "", java_type(t))
        return f"p{t.depth} -> Lc.readArray(p{t.depth}, {make}::new, {java_in(t.elem)})"
    return f"Lc::read{pascal(java_type(t))}"


def _java_load(i, p):
    k = p.type.kind
    if k in LINKED:
        return f"Lc.{'loadJoin' if k == 'JoinList' else 'findNode'}(l[{i}], a0)"
    if k == "CycleList":
        return f"Lc.loadCycle(l[{i}])"
    if k == "RandomList":
        return f"LcRandom.load(l[{i}])"
    return f"Lc.load(l[{i}], {java_in(p.type)})"


def _java_files(sig, sol, main):
    # LeetCode imports these packages implicitly
    files = {"Main.java": main, "Solution.java": "import java.util.*; import java.util.function.*; import java.util.stream.*; " + sol}
    if sig.uses("RandomList"):
        files["LcRandom.java"] = (LIB / "java" / "LcRandom.java.in").read_text()
    return files


def gen_java(sig, sol, src, bdir):
    n, h = len(sig.params), Hooks(sol, sig, "$.clone()")
    loads = [h.load(p, _java_load(i, p)) for i, p in enumerate(sig.params)]
    fields = ", ".join(f"{h.type(p, java_type(p.type))} p{i}" for i, p in enumerate(sig.params))
    parse = f"new Args({', '.join(loads)})"
    if sig.linked:
        parse = f"{{ var a0 = {loads[0]}; return new Args({', '.join(['a0'] + loads[1:])}); }}"
    call = f"new Solution().{sig.name}({', '.join(f'a.p{i}' for i in range(n))})"
    out = f"Lc.dump({h.result('r')})"
    if sig.checked:
        fn = {"ListIndex": "Lc.listIndex", "TreeVal": "Lc.treeVal", "RandomList": "LcRandom.dumpCopy"}[sig.ret.kind]
        solve, out = f"new Object[] {{{call}, a.p0}}", f"{fn}(r[0], r[1])"
    elif sig.mut is None:
        solve = call
    elif sig.void:
        solve = f"{{ {call}; return a.p{sig.mut}; }}"
    else:
        solve = f"new Object[] {{{call}, a.p{sig.mut}}}"
    main = f"""import java.util.*;

@SuppressWarnings("unchecked")
class Main {{
    record Args({fields}) {{}}

    public static void main(String[] argv) {{
        Lc.run({n},
            l -> {parse},
            a -> {solve},
            r -> {out});
    }}
}}
"""
    return _java_files(sig, sol, main)


def gen_java_class(sig, sol, src, bdir):
    fields = "\n".join([f"        {JAVA_SCALARS[k]} {f};" for f, k in sig.fields.items()]
                       + [f"        {JAVA_SCALARS[k]} r_{k};" for k in sig.results])
    load = solve = out = ""
    for i, c in enumerate(sig.calls):
        sl = slots(c)
        sets = "".join(f" Lc.skip(p); c.{f} = Lc.read{pascal(JAVA_SCALARS[p.type.kind])}(p);" for f, p in zip(sl, c.params))
        load += f'\n                case "{c.name}" -> {{ c.op = {i};{sets} }}'
        if i:
            ret = "" if c.void else f"c.r_{c.ret.kind} = "
            solve += f"\n                case {i} -> {ret}o.{c.name}({', '.join('c.' + f for f in sl)});"
        if not c.void:
            out += f"case {i} -> Lc.dump(c.r_{c.ret.kind}); "
    ctor = ", ".join(f"calls[0].{f}" for f in slots(sig.calls[0]))
    main = f"""import java.util.*;

class Main {{
    static final class Call {{
        int op;
{fields}
    }}

    static Call[] parse(String[] l) {{
        var ops = Lc.load(l[0], {java_in(Type("array", Type("string")))});
        var calls = new Call[ops.length];
        var p = new Lc.In(l[1]);
        for (int i = 0; i < ops.length; i++) {{
            var c = calls[i] = new Call();
            switch (ops[i]) {{{load}
                default -> throw new IllegalArgumentException("unknown operation " + ops[i]);
            }}
        }}
        return calls;
    }}

    static Call[] play(Call[] calls) {{
        var o = new {sig.name}({ctor});
        for (int i = 1; i < calls.length; i++) {{
            var c = calls[i];
            switch (c.op) {{{solve}
            }}
        }}
        return calls;
    }}

    static String format(Call[] calls) {{
        var out = new StringJoiner(",", "[", "]");
        for (var c : calls) out.add(switch (c.op) {{ {out}default -> "null"; }});
        return out.toString();
    }}

    public static void main(String[] argv) {{
        Lc.run(2, Main::parse, Main::play, Main::format);
    }}
}}
"""
    return _java_files(sig, sol, main)


def _java_params(sig):
    return ", ".join(f"{java_type(p.type)} {p.name}" for p in sig.params)


def stub_java_class(sig):
    out = f"class {sig.name} {{\n"
    for c in sig.calls:
        head = f"{sig.name}" if c is sig.calls[0] else f"{java_type(c.ret)} {c.name}"
        out += f"\n    public {head}({_java_params(c)}) {{\n        \n    }}\n"
    return out + "}\n"


def stub_java(sig, body=None):
    return (f"class Solution {{\n    public {java_type(sig.ret)} {sig.name}({_java_params(sig)}) {{\n"
            f"        {body or ''}\n    }}\n}}\n")


# ---------------------------------------------------------------- Rust

def rs_type(t, full=True):
    if t.kind in ("array", "list"):
        return f"Vec<{rs_type(t.elem, full)}>"
    tree = "std::rc::Rc<std::cell::RefCell<TreeNode>>" if full else "Rc<RefCell<TreeNode>>"
    return {"int": "i32", "long": "i64", "double": "f64", "bool": "bool", "string": "String", "char": "char",
            "ListNode": "Option<Box<ListNode>>", "TreeNode": f"Option<{tree}>", "void": "()",
            "TreeRef": f"Option<{tree}>", "TreeVal": f"Option<{tree}>"}.get(t.kind, f"Option<{tree.replace('TreeNode', 'Node')}>")


def _rs_load(i, p):
    k = p.type.kind
    if k in LINKED:
        return f"lc::{'load_join' if k == 'JoinList' else 'find_node'}(&l[{i}], &a0)"
    if k in SPECIAL:
        return f"lc::load_{ {'SharedList': 'shared', 'CycleList': 'cycle', 'RandomList': 'random'}[k] }(&l[{i}])"
    return f"lc::load::<{rs_type(p.type)}>(&l[{i}])"


def _rs_file(sig, sol, main, solution_struct=True):
    names = "ListNode, TreeNode" + (", Node" if any(sig.uses(k) for k in SHARED + ("RandomList",)) else "")
    return {"main.rs": f"""#![allow(dead_code, unused, non_snake_case, clippy::all)]
#[path = {json.dumps(str(LIB / 'rust' / 'lc.rs'))}]
mod lc;
use lc::{{{names}}};
{'struct Solution;' if solution_struct else ''}

{sol.rstrip()}

// ---- generated harness ----
{main}"""}


def gen_rust(sig, sol, src, bdir):
    n, h = len(sig.params), Hooks(sol, sig, "$.as_slice().to_vec()")
    exprs = [h.load(p, _rs_load(i, p)) for i, p in enumerate(sig.params)]
    loads = ", ".join(exprs) + ("," if n == 1 else "")
    parse = f"({loads})"
    if sig.linked:
        parse = f"{{ let a0 = {exprs[0]}; let rest = ({', '.join(exprs[1:])},); (a0, {', '.join(f'rest.{i}' for i in range(n - 1))}) }}"
    m = sig.mut
    lent = [(h.type(p, None) or "").startswith("&") for p in sig.params]  # tuned: borrowed, freed after the timed call
    args = ", ".join(f"&mut a.{i}" if i == m else f"&a.{i}" if lent[i] else f"a.{i}" for i in range(n))
    call = f"Solution::{snake(sig.name)}({args})"
    out = "lc::dump(r)"
    if any(sig.uses(k) for k in SPECIAL) or m is None and any(p.type.kind == "TreeNode" and p.name not in h.args for p in sig.params):
        # Keep: unlinks the nodes after the result is printed (reference cycles, deep recursive drops).
        # Without it the solution, as the only owner, would be timed freeing the tree.
        keep = ", ".join(f"lc::Keep(a.{i}.clone())" for i, p in enumerate(sig.params)
                         if p.type.kind in SHARED + ("RandomList", "TreeNode"))
        ret = "lc::Keep(r)" if sig.ret.kind == "RandomList" else "r"
        solve = f"|a| {{ let k = ({keep},); let r = {call}; ({ret}, k) }}"
        out = {"ListIndex": "lc::list_index(&r.0, &r.1.0.0)", "TreeVal": "lc::tree_val(&r.0, &r.1.0.0)",
               "RandomList": "lc::dump_copy(&r.0.0, &r.1.0.0)"}.get(sig.ret.kind, "lc::dump(&r.0)")
    elif h:
        rest = "".join(f"a.{i}, " for i in range(n) if lent[i])
        solve, out = f"|a| {{ let r = {call}; (r, ({rest})) }}", f"lc::dump(&{h.result('r.0')})"
    elif m is None:
        solve = f"|a| {call}"
    elif sig.void:
        solve = f"|mut a| {{ {call}; a.{m} }}"
    else:
        solve = f"|mut a| {{ let r = {call}; (r, a.{m}) }}"
    return _rs_file(sig, sol, f"""fn main() {{
    lc::run({n}, |l| {parse}, {solve}, |r| {out});
}}
""")


def gen_rust_class(sig, sol, src, bdir):
    fields = [f"    {f}: {rs_type(Type(k))}," for f, k in sig.fields.items()]
    fields += [f"    r_{k}: {rs_type(Type(k))}," for k in sig.results]
    load = solve = out = ""

    def arg(call, f):
        return f"std::mem::take(&mut {call}.{f})" if f.startswith("string") else f"{call}.{f}"

    for i, c in enumerate(sig.calls):
        sl = slots(c)
        sets = "".join(f" c.{f} = lc::arg(a, {k});" for k, f in enumerate(sl))
        load += f'\n            "{c.name}" => {{ c.op = {i};{sets} }}'
        if i:
            ret = "" if c.void else f"c.r_{c.ret.kind} = "
            solve += f"\n            {i} => {ret}obj.{snake(c.name)}({', '.join(arg('c', f) for f in sl)}),"
        if not c.void:
            out += f"\n            {i} => lc::dump(&c.r_{c.ret.kind}),"
    ctor = ", ".join(arg("calls[0]", f) for f in slots(sig.calls[0]))
    return _rs_file(sig, sol, f"""#[derive(Default)]
struct LcCall {{
    op: usize,
{chr(10).join(fields)}
}}

fn lc_parse(l: &[String]) -> Vec<LcCall> {{
    let ops: Vec<String> = lc::load(&l[0]);
    let lc::Json::Arr(args) = lc::parse_json(&l[1]) else {{ panic!("expected array") }};
    let mut calls = Vec::with_capacity(ops.len());
    for (op, a) in ops.iter().zip(&args) {{
        let mut c = LcCall::default();
        match op.as_str() {{{load}
            _ => panic!("unknown operation {{op}}"),
        }}
        calls.push(c);
    }}
    calls
}}

// the object is returned as well, so that dropping it is not timed
fn lc_play(mut calls: Vec<LcCall>) -> (Vec<LcCall>, {sig.name}) {{
    let mut obj = {sig.name}::new({ctor});
    for c in calls[1..].iter_mut() {{
        match c.op {{{solve}
            _ => unreachable!(),
        }}
    }}
    (calls, obj)
}}

fn main() {{
    lc::run(2, lc_parse, lc_play, |r| {{
        let out: Vec<String> = r.0.iter().map(|c| match c.op {{{out}
            _ => "null".to_string(),
        }}).collect();
        format!("[{{}}]", out.join(","))
    }});
}}
""", solution_struct=False)


def stub_rust_class(sig):
    out = f"struct {sig.name} {{\n\n}}\n\nimpl {sig.name} {{\n"
    for c in sig.calls:
        params = ", ".join(f"{snake(p.name)}: {rs_type(p.type, False)}" for p in c.params)
        if c is sig.calls[0]:
            out += f"\n    fn new({params}) -> Self {{\n        todo!()\n    }}\n"
        else:
            ret = "" if c.void else f" -> {rs_type(c.ret, False)}"
            out += f"\n    fn {snake(c.name)}(&mut self{', ' + params if params else ''}){ret} {{\n        todo!()\n    }}\n"
    return out + "}\n"


def stub_rust(sig, body=None):
    uses = "use std::cell::RefCell;\nuse std::rc::Rc;\n\n" if any(sig.uses(k) for k in ("TreeNode",) + SPECIAL) else ""
    params = ", ".join(f"{snake(p.name)}: {'&mut ' if p.mut else ''}{rs_type(p.type, False)}" for p in sig.params)
    ret = "" if sig.void else f" -> {rs_type(sig.ret, False)}"
    return (f"{uses}impl Solution {{\n    pub fn {snake(sig.name)}({params}){ret} {{\n"
            f"        {body if body is not None else 'todo!()'}\n    }}\n}}\n")


# ---------------------------------------------------------------- C++

def cpp_type(t):
    if t.kind in ("array", "list"):
        return f"vector<{cpp_type(t.elem)}>"
    return {"int": "int", "long": "long long", "double": "double", "bool": "bool", "string": "string", "char": "char",
            "ListNode": "ListNode*", "TreeNode": "TreeNode*", "void": "void", "SharedList": "ListNode*",
            "CycleList": "ListNode*", "JoinList": "ListNode*", "ListIndex": "ListNode*", "RandomList": "Node*",
            "TreeRef": "TreeNode*", "TreeVal": "TreeNode*"}[t.kind]


def _c_pre(sig, text):
    # struct/class Node only where needed: solutions of other problems may define their own
    return ("#define LC_RANDOM_LIST\n" if sig.uses("RandomList") else "") + text


def _c_join(pre, sol, src, post, out_name):
    """Concatenate with #line directives so compiler errors point at the solution file."""
    head = pre + f'#line 1 "{src}"\n' + sol.rstrip("\n") + "\n"
    return head + f'#line {head.count(chr(10)) + 2} "{out_name}"\n' + post


def _cpp_load(i, p):
    k = p.type.kind
    if k in LINKED:
        return f"lc::{'load_join' if k == 'JoinList' else 'find_node'}(l[{i}], a0)"
    if k == "CycleList":
        return f"lc::load_cycle(l[{i}])"
    return f"lc::load<{cpp_type(p.type)}>(l[{i}])"


CPP_PRE = '#include "lc.hpp"\nusing namespace std;\n'


def gen_cpp(sig, sol, src, bdir):
    n, h = len(sig.params), Hooks(sol, sig, "lc::copy($)")
    exprs = [h.load(p, _cpp_load(i, p)) for i, p in enumerate(sig.params)]
    first = ""
    if sig.linked:
        first, exprs[0] = f"auto a0 = {exprs[0]}; ", "a0"
    loads = ", ".join(exprs)
    call = f"Solution().{sig.name}({', '.join(f'get<{i}>(a)' for i in range(n))})"
    m = sig.mut
    out = f"lc::dump({h.result('r')})"
    if sig.checked:
        fn = {"ListIndex": "list_index", "TreeVal": "tree_val", "RandomList": "dump_copy"}[sig.ret.kind]
        solve, out = f"auto r = {call}; return std::make_pair(r, get<0>(a));", f"lc::{fn}(r.first, r.second)"
    elif m is None:
        solve = f"return {call};"
    elif sig.void:
        solve = f"{call}; return std::ref(get<{m}>(a));"
    else:
        solve = f"auto r = {call}; return std::make_pair(std::move(r), std::ref(get<{m}>(a)));"
    post = f"""
// ---- generated harness ----
int main() {{
    lc::run(
        {n},
        [](const vector<string>& l) {{ {first}return make_tuple({loads}); }},
        [](auto& a) {{ {solve} }},
        [](const auto& r) {{ return {out}; }});
}}
"""
    return {"main.cpp": _c_join(_c_pre(sig, CPP_PRE), sol, src, post, bdir / "main.cpp")}


def gen_cpp_class(sig, sol, src, bdir):
    fields = [f"    {cpp_type(Type(k))} {f}{{}};" for f, k in sig.fields.items()]
    fields += [f"    {cpp_type(Type(k))} r_{k}{{}};" for k in sig.results]
    load = solve = out = ""
    for i, c in enumerate(sig.calls):
        sl = slots(c)
        sets = "".join(f" c.{f} = lc::conv<{cpp_type(p.type)}>::load(a[{k}]);" for k, (f, p) in enumerate(zip(sl, c.params)))
        load += f'\n        {"else " if i else ""}if (ops[i] == "{c.name}") {{ c.op = {i};{sets} }}'
        if i:
            ret = "" if c.void else f"c.r_{c.ret.kind} = "
            solve += f"\n            case {i}: {ret}obj->{c.name}({', '.join('c.' + f for f in sl)}); break;"
        if not c.void:
            out += f"\n            case {i}: lc::conv<{cpp_type(c.ret)}>::dump(o, c.r_{c.ret.kind}); break;"
    ctor = ", ".join(f"calls[0].{f}" for f in slots(sig.calls[0]))
    post = f"""
// ---- generated harness ----
struct LcCall {{
    int op = 0;
{chr(10).join(fields)}
}};

static vector<LcCall> lc_parse(const vector<string>& l) {{
    auto ops = lc::load<vector<string>>(l[0]);
    auto args = lc::parse(l[1]);
    vector<LcCall> calls(ops.size());
    for (size_t i = 0; i < ops.size(); ++i) {{
        LcCall& c = calls[i];
        const auto& a = args.a[i].a;
        (void)a;{load}
        else throw runtime_error("unknown operation " + ops[i]);
    }}
    return calls;
}}

// the object is returned as well, so that destroying it is not timed
static auto lc_play(vector<LcCall>& calls) {{
    auto obj = make_unique<{sig.name}>({ctor});
    for (size_t i = 1; i < calls.size(); ++i) {{
        LcCall& c = calls[i];
        switch (c.op) {{{solve}
        }}
    }}
    return make_pair(std::ref(calls), std::move(obj));
}}

template <class R>
static string lc_format(const R& r) {{
    string o = "[";
    for (const LcCall& c : r.first) {{
        if (o.size() > 1) o += ',';
        switch (c.op) {{{out}
            default: o += "null";
        }}
    }}
    return o + "]";
}}

int main() {{
    lc::run(2, lc_parse, lc_play, [](const auto& r) {{ return lc_format(r); }});
}}
"""
    return {"main.cpp": _c_join(CPP_PRE, sol, src, post, bdir / "main.cpp")}


def stub_cpp_class(sig):
    out = f"class {sig.name} {{\npublic:\n"
    for c in sig.calls:
        params = ", ".join(f"{cpp_type(p.type)} {p.name}" for p in c.params)
        head = f"{sig.name}({params})" if c is sig.calls[0] else f"{cpp_type(c.ret)} {c.name}({params})"
        out += ("" if c is sig.calls[0] else "\n") + f"    {head} {{\n        \n    }}\n"
    return out + "};\n"


def stub_cpp(sig, body=None):
    def param(p):
        if p.type.depth > 0 or (p.mut and p.type.kind == "string"):
            return f"{cpp_type(p.type)}& {p.name}"
        return f"{cpp_type(p.type)} {p.name}"

    params = ", ".join(param(p) for p in sig.params)
    return (f"class Solution {{\npublic:\n    {cpp_type(sig.ret)} {sig.name}({params}) {{\n"
            f"        {body or ''}\n    }}\n}};\n")


# ---------------------------------------------------------------- C

C_BASE = {"int": "int", "long": "long long", "double": "double", "bool": "bool", "char": "char", "string": "char*",
          "ListNode": "struct ListNode*", "TreeNode": "struct TreeNode*", "SharedList": "struct ListNode*",
          "CycleList": "struct ListNode*", "JoinList": "struct ListNode*", "ListIndex": "struct ListNode*",
          "RandomList": "struct Node*", "TreeRef": "struct TreeNode*", "TreeVal": "struct TreeNode*"}
C_LOAD = {"int": "lc_to_int", "long": "lc_to_long", "double": "lc_to_double", "bool": "lc_to_bool",
          "char": "lc_to_char", "string": "lc_to_string", "ListNode": "lc_to_list", "TreeNode": "lc_to_tree",
          "SharedList": "lc_to_list", "CycleList": "lc_to_cycle", "JoinList": "lc_to_join",
          "RandomList": "lc_to_random", "TreeRef": "lc_find_node"}
C_WRITE = {"int": "lc_w_int", "long": "lc_w_long", "double": "lc_w_double", "bool": "lc_w_bool",
           "char": "lc_w_char", "string": "lc_w_string", "ListNode": "lc_w_list", "TreeNode": "lc_w_tree",
           "ListIndex": "lc_w_list_index", "TreeVal": "lc_w_tree_val", "RandomList": "lc_w_copy"}


def _c_check(t):
    if t.depth > 2:
        raise ValueError(f"C harness supports nesting depth <= 2, got {t}")


def _c_fields(t, x):
    B = C_BASE[t.base.kind]
    return {0: f"{B} {x};", 1: f"{B}* {x}; int {x}_n;", 2: f"{B}** {x}; int {x}_n; int* {x}_c;"}[t.depth]


def _c_load(t, x, j):
    B, L = C_BASE[t.base.kind], C_LOAD[t.base.kind]
    if t.kind in LINKED:
        return f"{x} = {L}({j}, a->p0);"
    if t.depth == 0:
        s = f"{x} = {L}({j});"
        if t.kind == "string":
            s += f" {x}_n = (int)strlen({x});"
        return s
    if t.depth == 1:
        return (f"{x}_n = {j}->n; {x} = calloc({j}->n + 1, sizeof({B})); "
                f"for (int i = 0; i < {j}->n; i++) {x}[i] = {L}(&{j}->a[i]);")
    return (f"{x}_n = {j}->n; {x} = calloc({j}->n + 1, sizeof({B}*)); {x}_c = calloc({j}->n + 1, sizeof(int)); "
            f"for (int i = 0; i < {j}->n; i++) {{ const lc_json* row = &{j}->a[i]; {x}_c[i] = row->n; "
            f"{x}[i] = calloc(row->n + 1, sizeof({B})); "
            f"for (int k = 0; k < row->n; k++) {x}[i][k] = {L}(&row->a[k]); }}")


def _c_write(t, x):
    W = C_WRITE[t.base.kind]
    if t.kind in CHECKED:
        return f"{W}(out, {x}, a->p0);"
    if t.depth == 0:
        return f"{W}(out, {x});"
    if t.depth == 1:
        return (f"fputc('[', out); for (int i = 0; i < {x}_n; i++) {{ if (i) fputc(',', out); {W}(out, {x}[i]); }} "
                f"fputc(']', out);")
    return (f"fputc('[', out); for (int i = 0; i < {x}_n; i++) {{ if (i) fputc(',', out); fputc('[', out); "
            f"for (int k = 0; k < {x}_c[i]; k++) {{ if (k) fputc(',', out); {W}(out, {x}[i][k]); }} "
            f"fputc(']', out); }} fputc(']', out);")


def _c_free(t, x):
    b = t.base.kind
    elem = {"string": "free({});", "ListNode": "lc_collect_list({});", "TreeNode": "lc_collect_tree({});",
            "SharedList": "lc_collect_list({});", "CycleList": "lc_collect_list({});", "JoinList": "lc_collect_list({});",
            "RandomList": "lc_collect_random({});"}.get(b, "")
    if t.depth == 0:
        return elem.format(x)
    if t.depth == 1:
        loop = f"for (int i = 0; i < {x}_n; i++) {elem.format(f'{x}[i]')} " if elem else ""
        return f"{loop}free({x});"
    inner = f"for (int k = 0; k < {x}_c[i]; k++) {elem.format(f'{x}[i][k]')} " if elem else ""
    return f"if ({x}) for (int i = 0; i < {x}_n; i++) {{ {inner}free({x}[i]); }} free({x}); free({x}_c);"


def gen_c(sig, sol, src, bdir):
    # @in/@out types are structs whose first field is their only malloc block; $ = the usual arguments
    # (pointer, size, ...), for @out after the struct (int* returnSize, ...)
    h = Hooks(sol, sig, "copy")
    for p in sig.params:
        _c_check(p.type)
    _c_check(sig.ret)
    fields = "\n".join("    " + (f"{h.type(p, None)} p{i};" if p.name in h.args else _c_fields(p.type, f"p{i}"))
                       for i, p in enumerate(sig.params))
    std = ["", "", "_n", "_c"]
    loads = "\n".join(f"    j = lc_parse(l[{i}]); {_c_load(p.type, f'a->p{i}', '(&j)')} lc_json_free(&j);"
                      if p.name not in h.args else
                      f"    {{ {_c_fields(p.type, 'x')} j = lc_parse(l[{i}]); {_c_load(p.type, 'x', '(&j)')} lc_json_free(&j); "
                      f"a->p{i} = {h.args[p.name][1].replace('$', ', '.join('x' + s for s in std[1:p.type.depth + 2]))}; {_c_free(p.type, 'x')} }}"
                      for i, p in enumerate(sig.params))
    loads += "".join(f"\n    a->p{i} = lc_copy(a->p{i}, a->p{i}_n * sizeof *a->p{i});"
                     for i, p in enumerate(sig.params) if h.load(p, "") == "copy")
    call_args = []
    for i, p in enumerate(sig.params):
        call_args.append(f"a->p{i}" if p.name in h.args else {0: f"a->p{i}", 1: f"a->p{i}, a->p{i}_n", 2: f"a->p{i}, a->p{i}_n, a->p{i}_c"}[p.type.depth])
    m = sig.mut
    if sig.void:
        res_fields, solve = "    int unused_;", f"{sig.name}({', '.join(call_args)});"
    else:
        res_fields = "    " + _c_fields(sig.ret, "v")
        extra = {0: [], 1: ["&r->v_n"], 2: ["&r->v_n", "&r->v_c"]}[sig.ret.depth]
        solve = f"r->v = {sig.name}({', '.join(call_args + extra)});"
    if h.ret(None):
        res_fields += f"\n    {h.ret(None)} raw;"
        solve = f"r->raw = {sig.name}({', '.join(call_args)});"
        prt = (f"r->v = {h.result(', '.join(['r->raw'] + extra))}; {_c_write(sig.ret, 'r->v')} "
               f"{_c_free(sig.ret, 'r->v')}")
    elif m is None:
        prt = _c_write(sig.ret, "r->v")
    elif sig.void:
        prt = _c_write(sig.params[m].type, f"a->p{m}")
    else:
        prt = f"fputc('[', out); {_c_write(sig.ret, 'r->v')} fputc(',', out); {_c_write(sig.params[m].type, f'a->p{m}')} fputc(']', out);"
    free_res = ""
    if not sig.void:
        # returning an input pointer (or a pointer into an input string) is tolerated: don't double free
        aliases = []
        for i, p in enumerate(sig.params):
            if p.name in h.args:
                continue
            if p.type.depth > 0 and sig.ret.depth > 0:
                aliases.append(f"(void*)r->v == (void*)a->p{i}")
            elif p.type.kind == "string" and sig.ret.kind == "string":
                aliases.append(f"(r->v >= a->p{i} && r->v <= a->p{i} + a->p{i}_n)")
        guard = f"if ({' || '.join(aliases)}) return; " if aliases else ""
        free_res = guard + _c_free(sig.ret, "r->v") if not h.ret(None) else "free(*(void**)&r->raw);"
    free_args = " ".join(f"free(*(void**)&a->p{i});" if p.name in h.args else _c_free(p.type, f"a->p{i}")
                         for i, p in enumerate(sig.params))
    string_lens = "".join(f" int p{i}_n;" for i, p in enumerate(sig.params) if p.type.kind == "string")
    post = f"""
// ---- generated harness ----
typedef struct {{
{fields}
   {string_lens} int unused_;
}} lc_args;

typedef struct {{
{res_fields}
}} lc_res;

static void* lc_gen_parse(char** l) {{
    lc_args* a = calloc(1, sizeof *a);
    lc_json j;
{loads}
    return a;
}}

static void lc_gen_solve(void* ap, void* rp) {{
    lc_args* a = ap;
    lc_res* r = rp;
    (void)r;
    {solve}
}}

static void lc_gen_print(FILE* out, void* rp, void* ap) {{
    lc_res* r = rp;
    lc_args* a = ap;
    (void)r;
    (void)a;
    {prt}
}}

static void lc_gen_free_res(void* rp, void* ap) {{
    lc_res* r = rp;
    lc_args* a = ap;
    (void)r;
    (void)a;
    {free_res}
}}

static void lc_gen_free_args(void* ap) {{
    lc_args* a = ap;
    {free_args}
    free(a);
}}

int main(void) {{
    lc_run(&(lc_problem){{{len(sig.params)}, sizeof(lc_res), lc_gen_parse, lc_gen_solve, lc_gen_print,
                         lc_gen_free_res, lc_gen_free_args}});
}}
"""
    return {"main.c": _c_join(_c_pre(sig, '#include "lc.h"\n'), sol, src, post, bdir / "main.c")}


def _c_method(sig, c):
    """LeetCode's function names: lRUCacheCreate, lRUCacheGet, ..."""
    return sig.name[0].lower() + sig.name[1:] + ("Create" if c is sig.calls[0] else pascal(c.name))


def gen_c_class(sig, sol, src, bdir):
    fields = [f"    {C_BASE[k]} {f};" for f, k in sig.fields.items()]
    fields += [f"    {C_BASE[k]} r_{k};" for k in sig.results]
    strings = [f for f, k in sig.fields.items() if k == "string"] + (["r_string"] if "string" in sig.results else [])
    load = solve = out = ""
    for i, c in enumerate(sig.calls):
        sl = slots(c)
        sets = "".join(f" c->{f} = {C_LOAD[p.type.kind]}(&v[{k}]);" for k, (f, p) in enumerate(zip(sl, c.params)))
        load += f'\n        {"else " if i else ""}if (!strcmp(op, "{c.name}")) {{ c->op = {i};{sets} }}'
        if i:
            ret = "" if c.void else f"c->r_{c.ret.kind} = "
            solve += f"\n            case {i}: {ret}{_c_method(sig, c)}({', '.join(['obj'] + ['c->' + f for f in sl])}); break;"
        if not c.void:
            out += f"\n            case {i}: {C_WRITE[c.ret.kind]}(out, c->r_{c.ret.kind}); break;"
    ctor = ", ".join(f"a->calls[0].{f}" for f in slots(sig.calls[0]))
    free = f"for (int i = 0; i < a->n; i++) {{ {' '.join(f'free(a->calls[i].{f});' for f in strings)} }}" if strings else ""
    prefix = _c_method(sig, sig.calls[0])[:-len("Create")]
    post = f"""
// ---- generated harness ----
typedef struct {{
    int op;
{chr(10).join(fields)}
}} lc_call;

typedef struct {{
    int n;
    lc_call* calls;
}} lc_args;

typedef struct {{
    {sig.name}* obj;
}} lc_res;

static void* lc_gen_parse(char** l) {{
    lc_args* a = calloc(1, sizeof *a);
    lc_json ops = lc_parse(l[0]), args = lc_parse(l[1]);
    a->n = ops.n;
    a->calls = calloc(ops.n + 1, sizeof *a->calls);
    for (int i = 0; i < ops.n; i++) {{
        const char* op = ops.a[i].s;
        const lc_json* v = args.a[i].a;
        lc_call* c = &a->calls[i];
        (void)v;{load}
        else lc_die("unknown operation");
    }}
    lc_json_free(&ops);
    lc_json_free(&args);
    return a;
}}

static void lc_gen_solve(void* ap, void* rp) {{
    lc_args* a = ap;
    {sig.name}* obj = {_c_method(sig, sig.calls[0])}({ctor});
    for (int i = 1; i < a->n; i++) {{
        lc_call* c = &a->calls[i];
        switch (c->op) {{{solve}
        }}
    }}
    ((lc_res*)rp)->obj = obj;
}}

static void lc_gen_print(FILE* out, void* rp, void* ap) {{
    lc_args* a = ap;
    (void)rp;
    fputc('[', out);
    for (int i = 0; i < a->n; i++) {{
        const lc_call* c = &a->calls[i];
        if (i) fputc(',', out);
        switch (c->op) {{{out}
            default: fputs("null", out);
        }}
    }}
    fputc(']', out);
}}

static void lc_gen_free_res(void* rp, void* ap) {{
    (void)ap;
    {prefix}Free(((lc_res*)rp)->obj);
}}

static void lc_gen_free_args(void* ap) {{
    lc_args* a = ap;
    {free}
    free(a->calls);
    free(a);
}}

int main(void) {{
    lc_run(&(lc_problem){{2, sizeof(lc_res), lc_gen_parse, lc_gen_solve, lc_gen_print,
                         lc_gen_free_res, lc_gen_free_args}});
}}
"""
    return {"main.c": _c_join('#include "lc.h"\n', sol, src, post, bdir / "main.c")}


def stub_c_class(sig):
    out = f"typedef struct {{\n    \n}} {sig.name};\n"
    for c in sig.calls:
        params = [f"{C_BASE[p.type.kind]} {p.name}" for p in c.params]
        if c is sig.calls[0]:
            rt = f"{sig.name}*"
        else:
            rt, params = "void" if c.void else C_BASE[c.ret.kind], [f"{sig.name}* obj"] + params
        out += f"\n{rt} {_c_method(sig, c)}({', '.join(params)}) {{\n    \n}}\n"
    return out + f"\nvoid {_c_method(sig, sig.calls[0])[:-len('Create')]}Free({sig.name}* obj) {{\n    \n}}\n"


def _c_param(p):
    B = C_BASE[p.type.base.kind]
    return {0: f"{B} {p.name}", 1: f"{B}* {p.name}, int {p.name}Size",
            2: f"{B}** {p.name}, int {p.name}Size, int* {p.name}ColSize"}[p.type.depth]


def stub_c(sig, body=None):
    params = [_c_param(p) for p in sig.params]
    note = ""
    if sig.void:
        rt = "void"
    else:
        B = C_BASE[sig.ret.base.kind]
        d = sig.ret.depth
        rt = B + "*" * d
        params += {0: [], 1: ["int* returnSize"], 2: ["int* returnSize", "int** returnColumnSizes"]}[d]
        if d == 1:
            note = "/**\n * Note: The returned array must be malloced, assume caller calls free().\n */\n"
        elif d == 2:
            note = ("/**\n * Return an array of arrays of size *returnSize.\n"
                    " * The sizes of the arrays are returned as *returnColumnSizes array.\n"
                    " * Note: Both returned array and *columnSizes array must be malloced, "
                    "assume caller calls free().\n */\n")
    return f"{note}{rt} {sig.name}({', '.join(params)}) {{\n    {body or ''}\n}}\n"


# ---------------------------------------------------------------- dispatch

GENERATORS = {"python": gen_python, "rust": gen_rust, "c": gen_c, "cpp": gen_cpp, "csharp": gen_csharp,
              "java": gen_java, "go": gen_go, "js": gen_js, "ts": gen_ts}
STUBS = {"python": stub_python, "rust": stub_rust, "c": stub_c, "cpp": stub_cpp, "csharp": stub_csharp,
         "java": stub_java, "go": stub_go, "js": stub_js, "ts": stub_ts}
CLASS_GENERATORS = {"python": gen_python_class, "rust": gen_rust_class, "c": gen_c_class, "cpp": gen_cpp_class,
                    "csharp": gen_csharp_class, "java": gen_java_class, "go": gen_go_class, "js": gen_js_class, "ts": gen_ts_class}
CLASS_STUBS = {"python": stub_python_class, "rust": stub_rust_class, "c": stub_c_class, "cpp": stub_cpp_class,
               "csharp": stub_csharp_class, "java": stub_java_class, "go": stub_go_class, "js": stub_js_class, "ts": stub_ts_class}


def harness(lang, sig, src, bdir):
    """Files (name -> content) to write into bdir to build the solution at src."""
    table = CLASS_GENERATORS if isinstance(sig, ClassSignature) else GENERATORS
    return table[lang](sig, Path(src).read_text(), Path(src), Path(bdir))


def stub(lang, sig, body=None):
    if isinstance(sig, ClassSignature):
        return CLASS_STUBS[lang](sig)
    return STUBS[lang](sig, body)


# ---------------------------------------------------------------- `new`

SPEC_TEMPLATE = '''"""{title} ({difficulty}) - https://leetcode.com/problems/{slug}/"""
TITLE = "{title}"
SIGNATURE = "{signature}"


def tests(rng):
    """LeetCode examples + edge cases + random cases (list of argument tuples)."""
    cases = [
    ]
    return cases


def bench(rng):
    """Large inputs at the constraint limits (list of argument tuples)."""
    return []


def reference({params}):
    """Slow-but-obviously-correct Python solution; output is compared exactly.
    Replace with check(args, got) -> True | "message" if several answers are valid."""
    raise NotImplementedError
'''


def cmd_new(a):
    sig = parse_signature(a.signature)
    pdir = ROOT / "problems" / a.dir
    if pdir.exists():
        sys.exit(f"{pdir} already exists")
    pdir.mkdir(parents=True)
    slug = re.sub(r"^\d+-", "", a.dir)
    title = a.title or slug.replace("-", " ").title()
    params = "ops, args" if isinstance(sig, ClassSignature) else ", ".join(p.name for p in sig.params)
    (pdir / "spec.py").write_text(SPEC_TEMPLATE.format(
        title=title, difficulty=a.difficulty, slug=slug, signature=a.signature, params=params))
    for lang, (_, fname) in LANGS.items():
        (pdir / fname).write_text(stub(lang, sig))
    print(f"created {pdir.relative_to(ROOT)}: spec.py + {len(LANGS)} stubs")


# ---------------------------------------------------------------- selftest

SELFTEST = [
    "echo(x: int) -> int",
    "echo(x: long) -> long",
    "echo(x: double) -> double",
    "echo(x: bool) -> bool",
    "echo(x: string) -> string",
    "echo(x: char) -> char",
    "echo(x: int[]) -> int[]",
    "echo(x: long[]) -> long[]",
    "echo(x: double[]) -> double[]",
    "echo(x: bool[]) -> bool[]",
    "echo(x: string[]) -> string[]",
    "echo(x: char[]) -> char[]",
    "echo(x: int[][]) -> int[][]",
    "echo(x: string[][]) -> string[][]",
    "echo(x: char[][]) -> char[][]",
    "echo(x: list<int>) -> list<int>",
    "echo(x: list<string>) -> list<string>",
    "echo(x: list<list<int>>) -> list<list<int>>",
    "echo(x: list<list<string>>) -> list<list<string>>",
    "echo(x: ListNode) -> ListNode",
    "echo(x: TreeNode) -> TreeNode",
    "echo(x: ListNode[]) -> ListNode[]",
    "echo(x: list<TreeNode>) -> list<TreeNode>",
    "echo(mut x: int[]) -> void",
    "echo(mut x: int[][]) -> void",
    "echo(mut x: char[][]) -> void",
    "echo(mut x: char[]) -> void",
    "echo(mut x: ListNode) -> void",
    "echo(mut x: TreeNode) -> void",
    "echo(mut x: int[], k: int) -> int",
    "echo(a: int, b: string, c: int[][], x: TreeNode, e: double) -> TreeNode",
]

STR_CHARS = "abcXYZ019 _-/\"\\\n\täö€😀"
CHAR_CHARS = "abzAZ09.#\"\\ "


def _echo_param(sig):
    return max((i for i, p in enumerate(sig.params) if p.type == sig.ret), default=None)


def _c_echo(p):
    t, x = p.type, p.name
    B = C_BASE[t.base.kind]
    cp = (lambda e: f"strdup({e})") if t.base.kind == "string" else (lambda e: e)
    if t.depth == 0:
        return f"return {cp(x)};"
    if t.depth == 1:
        return (f"*returnSize = {x}Size; {B}* r = malloc(sizeof({B}) * ({x}Size + 1)); "
                f"for (int i = 0; i < {x}Size; i++) r[i] = {cp(f'{x}[i]')}; return r;")
    return (f"*returnSize = {x}Size; *returnColumnSizes = malloc(sizeof(int) * ({x}Size + 1)); "
            f"{B}** r = malloc(sizeof({B}*) * ({x}Size + 1)); "
            f"for (int i = 0; i < {x}Size; i++) {{ (*returnColumnSizes)[i] = {x}ColSize[i]; "
            f"r[i] = malloc(sizeof({B}) * ({x}ColSize[i] + 1)); "
            f"for (int k = 0; k < {x}ColSize[i]; k++) r[i][k] = {cp(f'{x}[i][k]')}; }} return r;")


def echo_body(lang, sig):
    if sig.void:
        return "pass" if lang == "python" else ""
    p = sig.params[_echo_param(sig)]
    if lang == "c":
        return _c_echo(p)
    name = snake(p.name) if lang == "rust" else p.name
    return {"python": f"return {name}", "rust": name, "go": f"return {name}"}.get(lang, f"return {name};")


def echo_expected(sig, args):
    if sig.void:
        return args[sig.mut]
    r = args[_echo_param(sig)]
    return r if sig.mut is None else [r, args[sig.mut]]


def random_tree(rng):
    n = rng.choice([0, 1, 2, 5, 9, 15])
    if n == 0:
        return []
    root = {"v": rng.randint(-50, 50), "l": None, "r": None}
    nodes = [root]
    for _ in range(n - 1):
        node, side = rng.choice(nodes), rng.choice("lr")
        while node[side] is not None:
            node, side = node[side], rng.choice("lr")
        node[side] = {"v": rng.randint(-50, 50), "l": None, "r": None}
        nodes.append(node[side])
    out, queue = [], [root]
    for node in queue:
        if node is None:
            out.append(None)
        else:
            out.append(node["v"])
            queue += [node["l"], node["r"]]
    while out[-1] is None:
        out.pop()
    return out


def random_value(t, rng):
    k = t.kind
    if k == "int":
        return rng.choice([0, -1, 2**31 - 1, -(2**31), rng.randint(-1000, 1000), rng.randint(-(2**31), 2**31 - 1)])
    if k == "long":  # JS numbers are exact only up to 2^53
        return rng.choice([0, -1, 2**53 - 1, -(2**53 - 1), rng.randint(-(2**53), 2**53)])
    if k == "double":
        return rng.choice([0.0, -2.5, 0.1, 1e-7, 123456.789, 3.0, rng.uniform(-1e6, 1e6)])
    if k == "bool":
        return rng.random() < 0.5
    if k == "char":
        return rng.choice(CHAR_CHARS)
    if k == "string":
        return "".join(rng.choice(STR_CHARS) for _ in range(rng.choice([0, 1, 5, 20])))
    if k == "ListNode":
        return [rng.randint(-100, 100) for _ in range(rng.choice([0, 1, 2, 7]))]
    if k == "TreeNode":
        return random_tree(rng)
    return [random_value(t.elem, rng) for _ in range(rng.choice([0, 1, 3, 6]))]


def cmd_selftest(a):
    from concurrent.futures import ThreadPoolExecutor
    from types import SimpleNamespace

    import gen_selftest
    import run

    langs = [x.strip() for x in a.lang.split(",") if x.strip()]
    root = run.BUILD / "selftest"
    shutil.rmtree(root, ignore_errors=True)
    run.memtime()
    jobs = []
    custom = {c["signature"]: c for c in gen_selftest.CUSTOM}
    texts = SELFTEST + list(custom)
    for idx, text in enumerate(texts):
        sig = run.gen.parse_signature(text)  # not the classes of __main__: harness() tells them apart by type
        pdir = root / f"{idx:02d}"
        pdir.mkdir(parents=True)
        c = custom.get(text)
        for lang in langs:
            code = c["code"][lang].lstrip("\n") if c else stub(lang, sig, echo_body(lang, sig))
            (pdir / LANGS[lang][1]).write_text(code)
        rng = random.Random(idx)
        cases = [c["case"](rng) if c else tuple(random_value(p.type, rng) for p in sig.params) for _ in range(40)]
        run.write_input(pdir / "tests.in", 1, cases)

        def check(args, got, sig=sig, c=c):
            want = c["expected"](*args) if c else echo_expected(sig, args)
            return run.same(got, want) or f"expected {run.short(want)}"

        jobs += [(text, sig, pdir, lang, cases, SimpleNamespace(check=check)) for lang in langs]

    def one(job):
        text, sig, pdir, lang, cases, spec = job
        try:
            cmd = run.build(lang, pdir, pdir / lang, sig)
        except Exception as e:
            return f"build failed: {e}"
        p = run.execute(cmd, pdir / "tests.in")
        if p.rc != 0:
            return f"exit code {p.rc}: {p.err.strip()[-500:]}"
        fails = run.verify(spec.check, cases, p.out)
        return fails[0] if fails else None

    with ThreadPoolExecutor(a.jobs) as ex:
        results = list(ex.map(one, jobs))

    by_sig = {}
    for (text, _, _, lang, _, _), err in zip(jobs, results):
        by_sig.setdefault(text, {})[lang] = err
    width = max(map(len, SELFTEST))
    label = lambda t: t if len(t) <= width else t[:width - 3] + "..."
    print(f"{'signature':<{width}}  " + " ".join(f"{LANGS[l][0][:6]:>6}" for l in langs))
    for text in texts:
        print(f"{label(text):<{width}}  " + " ".join(f"{'ok' if by_sig[text][l] is None else 'FAIL':>6}" for l in langs))
    failures = [(t, l, e) for t, d in by_sig.items() for l, e in d.items() if e]
    for t, l, e in failures:
        print(f"\n[{LANGS[l][0]}] {t}\n  " + e.replace("\n", "\n  "))
    print(f"\n{len(results) - len(failures)}/{len(results)} passed")
    sys.exit(1 if failures else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="create a problem directory with spec.py and solution stubs")
    n.add_argument("dir", help="e.g. 0020-valid-parentheses")
    n.add_argument("signature")
    n.add_argument("--title")
    n.add_argument("--difficulty", choices=["Easy", "Medium", "Hard"], default="Medium")
    s = sub.add_parser("selftest", help="echo round-trip of every supported type in every language")
    s.add_argument("--lang", default=",".join(LANGS))
    s.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    {"new": cmd_new, "selftest": cmd_selftest}[a.cmd](a)


if __name__ == "__main__":
    main()
