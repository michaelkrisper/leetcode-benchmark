"use strict";
// Syntax highlighting, shared by the dashboard and the learning module: highlight(code, lang) -> one HTML string per line
const highlight = (() => {
  const set = (s) => new Set(s.split(/\s+/).filter(Boolean));
  const CC = String.raw`\/\/[^\n]*|\/\*[\s\S]*?(?:\*\/|$)`;
  const DQ = String.raw`"(?:\\.|[^"\\\n])*"`;
  const SQ = String.raw`'(?:\\.|[^'\\\n])*'`;
  const NUM = String.raw`\b(?:0[xX][\da-fA-F_]+|0[bB][01_]+|0[oO][0-7_]+|\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d[\d_]*)?)(?:[A-Za-z_]\w*)?`;
  const IDENT = String.raw`[A-Za-z_$][\w$]*`;
  const PRE = String.raw`(?<=^|\n)[ \t]*#[ \t]*[A-Za-z_]+`;
  const C_KW = "auto break case const continue default do else enum extern for goto if inline register restrict return sizeof static struct switch typedef union volatile while";
  const C_TY = "char double float int long short signed unsigned void bool _Bool size_t ssize_t ptrdiff_t FILE";
  const CPP_KW = C_KW + " alignas alignof and asm catch class concept consteval constexpr constinit const_cast co_await co_return co_yield decltype delete dynamic_cast explicit export final friend mutable namespace new noexcept not operator or override private protected public reinterpret_cast requires static_assert static_cast template this thread_local throw try typeid typename using virtual";
  const CPP_TY = C_TY + " string string_view vector array deque list forward_list map multimap set multiset unordered_map unordered_set unordered_multimap pair tuple queue priority_queue stack bitset optional function std";
  const JS_KW = "async await break case catch class const continue debugger default delete do else export extends finally for function if import in instanceof let new of return static super switch this throw try typeof var void while with yield get set from as";
  const SPECS = {
    python: {
      parts: [["c", "#[^\\n]*"],
        ["s", String.raw`(?:[rRbBuUfF]{1,2})?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')`],
        ["m", String.raw`@[A-Za-z_][\w.]*`]],
      kw: "and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case",
      lit: "True False None self cls",
      ty: "int float str bool list dict set tuple bytes bytearray object frozenset complex",
    },
    rust: {
      parts: [["c", CC],
        ["s", String.raw`b?r(?<rh>#*)"[\s\S]*?"\k<rh>|b?"(?:\\[\s\S]|[^"\\])*"|b?'(?:\\(?:u\{[\da-fA-F]+\}|x[\da-fA-F]{2}|.)|[^'\\\n])'`],
        ["m", String.raw`#!?\[[^\]\n]*\]`],
        ["ty", String.raw`'[A-Za-z_]\w*(?!')`]],
      kw: "as async await break const continue crate dyn else enum extern fn for if impl in let loop match mod move mut pub ref return self Self static struct super trait type unsafe use where while",
      lit: "true false None Some Ok Err",
      ty: "i8 i16 i32 i64 i128 isize u8 u16 u32 u64 u128 usize f32 f64 bool char str",
      macro: true,
    },
    c: {
      parts: [["c", CC], ["m", PRE], ["s", String.raw`${DQ}|${SQ}|(?<=#[ \t]*include[ \t]*)<[^>\n]*>`]],
      kw: C_KW, lit: "NULL true false", ty: C_TY, tyRe: /^\w+_t$/,
    },
    cpp: {
      parts: [["c", CC], ["m", PRE],
        ["s", String.raw`R"(?<cd>[^(\s]*)\([\s\S]*?\)\k<cd>"|${DQ}|${SQ}|(?<=#[ \t]*include[ \t]*)<[^>\n]*>`]],
      kw: CPP_KW, lit: "NULL nullptr true false", ty: CPP_TY, tyRe: /^\w+_t$/,
    },
    csharp: {
      parts: [["c", CC], ["m", PRE],
        ["s", String.raw`"""[\s\S]*?"""|\$?@"(?:""|[^"])*"|@\$"(?:""|[^"])*"|\$?${DQ}|${SQ}`]],
      kw: "abstract as base break case catch checked class const continue default delegate do else enum event explicit extern finally fixed for foreach goto if implicit in interface internal is lock namespace new operator out override params private protected public readonly ref return sealed sizeof stackalloc static struct switch this throw try typeof unchecked unsafe using virtual volatile while var async await yield record init get set when where nameof dynamic",
      lit: "true false null",
      ty: "bool byte sbyte char decimal double float int uint long ulong short ushort object string void nint nuint",
    },
    java: {
      parts: [["c", CC], ["s", String.raw`"""[\s\S]*?"""|${DQ}|${SQ}`], ["m", String.raw`@[A-Za-z_][\w.]*`]],
      kw: "abstract assert break case catch class continue default do else enum extends final finally for if implements import instanceof interface native new package private protected public record return sealed static strictfp super switch synchronized this throw throws transient try var void volatile while yield",
      lit: "true false null",
      ty: "boolean byte char double float int long short",
    },
    go: {
      parts: [["c", CC], ["s", String.raw`\x60[^\x60]*\x60|${DQ}|${SQ}`]],
      kw: "break case chan const continue default defer else fallthrough for func go goto if import interface map package range return select struct switch type var",
      lit: "true false nil iota",
      ty: "bool byte complex64 complex128 error float32 float64 int int8 int16 int32 int64 rune string uint uint8 uint16 uint32 uint64 uintptr any",
    },
    js: {
      parts: [["c", CC], ["s", String.raw`${DQ}|${SQ}|\x60(?:\\[\s\S]|[^\x60\\])*\x60`]],
      kw: JS_KW, lit: "true false null undefined NaN Infinity", ty: "",
    },
    ts: {
      parts: [["c", CC], ["s", String.raw`${DQ}|${SQ}|\x60(?:\\[\s\S]|[^\x60\\])*\x60`], ["m", String.raw`@[A-Za-z_][\w.]*`]],
      kw: JS_KW + " abstract declare enum implements infer interface is keyof module namespace private protected public readonly type unique override satisfies asserts",
      lit: "true false null undefined NaN Infinity",
      ty: "number string boolean any unknown never void object bigint symbol",
    },
  };
  for (const spec of Object.values(SPECS)) {
    const parts = [...spec.parts, ["n", NUM], ["id", IDENT]];
    spec.cls = parts.map((p) => p[0]);
    spec.re = new RegExp(parts.map((p, i) => `(?<g${i}>${p[1]})`).join("|"), "g");
    spec.kw = set(spec.kw);
    spec.lit = set(spec.lit);
    spec.ty = set(spec.ty);
  }
  const ESC = { "&": "&amp;", "<": "&lt;", ">": "&gt;" };
  const esc = (s) => s.replace(/[&<>]/g, (c) => ESC[c]);

  function classify(w, code, start, end, spec) {
    let j = end;
    while (code[j] === " " || code[j] === "\t") j++;
    const nx = code[j] || "";
    if (start > 0 && code[start - 1] === ".") return nx === "(" ? "fn" : null; // member access
    if (spec.kw.has(w)) return "kw";
    if (spec.lit.has(w)) return "l";
    if (spec.ty.has(w) || (spec.tyRe && spec.tyRe.test(w))) return "ty";
    if (/\bnew\s+$/.test(code.slice(Math.max(0, start - 12), start))) return "ty";
    if (nx === "(") return "fn";
    if (spec.macro && nx === "!" && code[j + 1] !== "=") return "fn";
    if (/^[A-Z][A-Z0-9_]+$/.test(w)) return "l";
    if (/^[A-Z]/.test(w)) return "ty";
    return null;
  }

  // returns one HTML string per source line
  return function (code, lang) {
    const spec = SPECS[lang];
    const lines = [""];
    const push = (text, cls) => {
      const parts = text.split("\n");
      parts.forEach((p, i) => {
        if (i > 0) lines.push("");
        if (p) lines[lines.length - 1] += cls ? `<span class="t-${cls}">${esc(p)}</span>` : esc(p);
      });
    };
    if (!spec) {
      push(code, null);
      return lines;
    }
    const re = spec.re;
    re.lastIndex = 0;
    let last = 0, m;
    while ((m = re.exec(code))) {
      if (m[0] === "") { re.lastIndex++; continue; }
      if (m.index > last) push(code.slice(last, m.index), null);
      let i = 0;
      while (m.groups["g" + i] === undefined) i++;
      let cls = spec.cls[i];
      if (cls === "id") cls = classify(m[0], code, m.index, re.lastIndex, spec);
      push(m[0], cls);
      last = re.lastIndex;
    }
    if (last < code.length) push(code.slice(last), null);
    return lines;
  };
})();
