"use strict";
(() => {
  const DATA = JSON.parse(document.getElementById("learn-data").textContent);
  const app = document.getElementById("app"), nav = document.getElementById("steps"), tip = document.getElementById("tip");
  const LANGS = Object.keys(DATA.langs);
  const store = { get: (k, d) => { try { return JSON.parse(localStorage.getItem("learn-" + k)) ?? d; } catch (e) { return d; } }, set: (k, v) => { try { localStorage.setItem("learn-" + k, JSON.stringify(v)); } catch (e) { /* file:// without storage */ } } };
  let lang = store.get("lang", "c"), done = new Set(store.get("done", []));
  if (!LANGS.includes(lang)) lang = "c";
  const PAGES = [{ id: "start", title: "Start here" }, ...LESSONS, { id: "sheet", title: "Cheat sheet" }];
  const number = (id) => LESSONS.findIndex((l) => l.id === id) + 1;

  function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v == null || v === false) continue;
      if (k === "class") el.className = v;
      else if (k === "html") el.innerHTML = v; // only texts from lessons.js and highlighted code
      else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? "" : String(v));
    }
    for (const k of kids.flat(3)) if (k != null && k !== false && k !== "") el.append(k);
    return el;
  }
  const digits = (v, d) => v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  const factor = (g) => "×" + digits(g, g >= 99.5 ? 0 : g >= 9.95 ? 1 : 2);
  const ms = (v) => (v < 1 ? digits(v, v < 0.1 ? 3 : 2) : digits(v, v >= 100 ? 0 : 1)) + " ms";
  const link = (nr, problem, title, l) => h("a", { href: `index.html#/p/${problem}${l ? "/" + l : ""}` }, title || "#" + nr);
  function withTip(el, build) {
    const place = (e) => { tip.style.left = Math.max(8, Math.min(e.clientX + 14, innerWidth - tip.offsetWidth - 8)) + "px"; tip.style.top = Math.max(8, Math.min(e.clientY + 14, innerHeight - tip.offsetHeight - 8)) + "px"; };
    el.addEventListener("pointerenter", (e) => { tip.replaceChildren(...build()); tip.hidden = false; place(e); });
    el.addEventListener("pointermove", place);
    el.addEventListener("pointerleave", () => { tip.hidden = true; });
    return el;
  }
  const tipRow = (v, l) => h("div", { class: "tr" }, h("span", { class: "tv" }, v), h("span", { class: "tl" }, l));

  // ---------- data of a lesson ----------
  const FLAG_CODE = {
    c: ["gcc -O2 main.c", "clang -O3 -march=native main.c"],
    go: ["go build", "GOAMD64=v3 go build"],
    rust: ["rustc -C opt-level=3 main.rs\n\n# or in a Cargo project:\ncargo build --release", "rustc -C opt-level=3 -C target-cpu=native -C codegen-units=1 -C lto=fat -C panic=abort main.rs\n\n# or in Cargo.toml:\n[profile.release]\nlto = \"fat\"\ncodegen-units = 1\npanic = \"abort\"\n# and: RUSTFLAGS=\"-C target-cpu=native\" cargo build --release"],
    csharp: ["dotnet main.dll", "DOTNET_TieredCompilation=0 dotnet main.dll\n\n# or permanently in the .csproj file:\n<TieredCompilation>false</TieredCompilation>"],
    python: ["python3 main.py", "PYTHON_JIT=1 python3 main.py"],
  };
  /** [{key, lang, label, gain, lo, hi, item}] for the chart and the code view. */
  function rowsOf(id) {
    if (id === "flags") return DATA.flags.map((f) => ({ key: f.lang, lang: f.lang, label: DATA.langs[f.lang], ...f, changed: 0 }));
    const items = DATA.levers[id] || [];
    const names = new Map(items.map((i) => [i.nr, i.title]));
    const label = (i) => id === "builtins" ? i.title : id === "special" ? `${DATA.langs[i.lang]}: ${{ hasher: "own hash function", codes: "character codes", array: "array as stack", slice: "Span instead of Substring" }[i.change]} (#${i.nr})`
      : id === "myths" ? `${DATA.langs[i.lang]}: ${{ stackalloc: "stackalloc", typed: "Int32Array", capacity: "reserve the size" }[i.change]} (#${i.nr})` : DATA.langs[i.lang];
    const rows = items.filter((i) => i.time).map((i) => ({ key: i.nr + i.lang + i.change, lang: i.lang, label: label(i), item: i, changed: i.changed, ...i.time, problems: names.size }));
    if (id === "myths") {
      const c = (DATA.flags.find((f) => f.lang === "c") || { each: [] }).each.find((x) => x[3] === 11);
      if (c) rows.push({ key: "c11", lang: "c", label: "C: clang -O3 instead of gcc -O2 (#11)", gain: c[0], lo: c[1], hi: c[2], flag: true });
    }
    return rows;
  }
  const rowFor = (id, l = lang) => rowsOf(id).filter((r) => r.lang === l).sort((a, b) => b.gain - a.gain)[0];

  // ---------- gain chart: distance from x1 on a logarithmic axis, with the range over the runs ----------
  const NICE = [0.25, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
  function gainChart(rows, current, pick) {
    const lo = Math.min(1, ...rows.map((r) => r.lo)) * 0.95, hi = Math.max(1.5, ...rows.map((r) => r.hi)) * 1.05;
    const pct = (v) => (100 * Math.log(v / lo)) / Math.log(hi / lo);
    const ticks = NICE.filter((t) => t >= lo && t <= hi);
    const wrap = h("div", { class: "gains" + (rows.some((r) => r.label.length > 14) ? " wide" : "") });
    for (const r of rows.slice().sort((a, b) => b.gain - a.gain)) {
      const a = Math.min(pct(1), pct(r.gain)), b = Math.max(pct(1), pct(r.gain));
      const track = h("div", { class: "g-track" }, ticks.map((t) => h("i", { class: "vio-grid" + (t === 1 ? " one" : ""), style: `left:${pct(t)}%` })),
        h("i", { class: "g-line", style: `left:${a}%;width:${b - a}%` }), h("i", { class: "g-dot", style: `left:${pct(r.gain)}%` }),
        r.hi > r.lo && h("i", { class: "whisker", style: `left:${pct(r.lo)}%;width:${pct(r.hi) - pct(r.lo)}%` }));
      const el = h(pick && !r.flag ? "button" : "div", { class: "g-row" + (r.key === current ? " on" : ""), type: pick && !r.flag ? "button" : null, onclick: pick && !r.flag && (() => pick(r)) },
        h("span", { class: "g-name" }, r.label), track, h("span", { class: "g-val num" }, factor(r.gain)));
      wrap.append(withTip(el, () => [h("div", { class: "tl" }, r.label), tipRow(factor(r.gain), "as fast"), r.hi > r.lo ? tipRow(`${factor(r.lo)} – ${factor(r.hi)}`, "range over the runs") : "", r.before ? tipRow(`${ms(r.before)} → ${ms(r.after)}`, "all benchmark cases") : ""].filter(Boolean)));
    }
    wrap.append(h("div", { class: "g-row axis" }, h("span"), h("div", { class: "vio-axis" }, ticks.map((t) => h("span", { style: `left:${pct(t)}%` }, "×" + t))), h("span")));
    return wrap;
  }

  // ---------- code comparison ----------
  function codeView(item) {
    const a = highlight(item.codeBefore.replace(/\n$/, ""), item.lang), b = highlight(item.codeAfter.replace(/\n$/, ""), item.lang);
    const side = (lines, col, cls) => h("pre", { class: "code cmp" }, h("code", { html: item.rows.map((r) => r[col] < 0 ? '<span class="line empty"> </span>'
      : `<span class="line${r[2] ? " " + cls : ""}" data-n="${r[col] + 1}"><span class="lc">${lines[r[col]] || " "}</span></span>`).join("") }));
    return h("div", { class: "compare" },
      h("div", null, h("div", { class: "cmp-head" }, h("span", { class: "tag before" }, "before"), `${item.linesBefore} lines`), side(a, 0, "del")),
      h("div", null, h("div", { class: "cmp-head" }, h("span", { class: "tag after" }, "after"), `${item.linesAfter} lines, ${item.changed} of them new or changed`), side(b, 1, "ins")));
  }
  const plainCode = (l) => h("div", { class: "compare" }, [0, 1].map((i) => h("div", null, h("div", { class: "cmp-head" }, h("span", { class: "tag " + (i ? "after" : "before") }, i ? "after" : "before")), h("pre", { class: "code cmp wrap" }, h("code", null, FLAG_CODE[l][i])))));

  // ---------- shared pieces ----------
  function langCtl(refresh) {
    return h("div", { class: "filters" }, h("label", null, "Your language", h("div", { class: "seg", role: "group", "aria-label": "Language" },
      LANGS.map((l) => h("button", { type: "button", "aria-pressed": String(l === lang), onclick: () => { lang = l; store.set("lang", l); refresh(); } }, DATA.langs[l])))));
  }
  const kpi = (label, value, sub) => h("div", { class: "kpi" }, h("div", { class: "kpi-label" }, label), h("div", { class: "kpi-value" }, value), sub && h("div", { class: "kpi-sub" }, sub));
  function quiz(q) {
    const why = h("p", { class: "quiz-why", hidden: true }, h("strong"), " ", q.why);
    const buttons = q.a.map((text, i) => h("button", { type: "button", class: "quiz-a", onclick: () => {
      buttons.forEach((b, k) => b.classList.toggle("right", k === q.right));
      if (i !== q.right) buttons[i].classList.add("wrong");
      why.firstChild.textContent = i === q.right ? "✓ Right." : "✗ Not quite.";
      why.hidden = false;
    } }, text));
    return h("section", { class: "card" }, h("h2", null, "Check yourself"), h("p", { class: "quiz-q" }, q.q), h("div", { class: "quiz" }, buttons), why);
  }
  function pager(id) {
    const i = PAGES.findIndex((p) => p.id === id), prev = PAGES[i - 1], next = PAGES[i + 1];
    return h("div", { class: "pager-row" }, prev ? h("a", { class: "btn", href: "#/" + prev.id }, "← " + prev.title) : h("span"), next && h("a", { class: "btn primary", href: "#/" + next.id }, next.title + " →"));
  }

  // ---------- lesson ----------
  function lesson(L) {
    const rows = rowsOf(L.id), also = DATA.also[L.id] || [];
    let cur = rowFor(L.id) || rows.filter((r) => !r.flag)[0];
    const top = h("div", { class: "kpis" }), code = h("div"), codeCap = h("p", { class: "caption" }), chart = h("div");
    const perLang = !["builtins", "special", "myths"].includes(L.id);
    function show() {
      if (!cur) return;
      const it = cur.item;
      chart.replaceChildren(gainChart(rows, cur.key, (r) => { cur = r; if (perLang) { lang = r.lang; store.set("lang", lang); render(); } else show(); }));
      top.replaceChildren(
        kpi(perLang ? "Speedup in " + DATA.langs[cur.lang] : cur.label, factor(cur.gain), cur.hi > cur.lo ? `${factor(cur.lo)} – ${factor(cur.hi)} over the separate runs` : ""),
        it ? kpi("Time", ms(cur.after), "instead of " + ms(cur.before)) : cur.problems ? kpi("Measured on", `${cur.problems} problems`, "geometric mean, options only") : kpi("Measured on", "1 problem", "options only"),
        it ? kpi("Source code", `${it.linesBefore} → ${it.linesAfter} lines`, `${it.changed} written new, ${it.gone} dropped`) : kpi("Source code", "unchanged", "0 lines"));
      code.replaceChildren(it ? codeView(it) : plainCode(cur.lang));
      codeCap.replaceChildren(...(it ? [link(it.nr, it.problem, it.title, it.lang), ` in ${DATA.langs[it.lang]}. Changed lines are marked. Comments and empty lines are not counted.`] : ["The same source file, built and started differently."]));
    }
    const scene = SCENES[L.id] && player(h, SCENES[L.id]());
    app.replaceChildren(...[
      h("div", { class: "page-head" }, h("div", null, h("div", { class: "eyebrow" }, `Lesson ${number(L.id)} of ${LESSONS.length} · ${L.group}`), h("h1", null, L.title), h("p", { class: "lead" }, L.idea))),
      perLang && langCtl(render),
      perLang && cur && cur.lang !== lang && h("p", { class: "caption" }, `No example in ${DATA.langs[lang]} in this lesson, so ${DATA.langs[cur.lang]} is shown.`),
      top,
      scene && h("section", { class: "card" }, h("h2", null, "What happens"), h("p", { class: "caption" }, "Both sides solve the same task on the same clock. This is a simplified model to understand the effect. The measured numbers are above and below."), scene.el),
      h("section", { class: "card" }, h("h2", null, L.id === "myths" ? "Why it hardly matters" : "Why it is faster"), h("div", { class: "prose" }, L.why.map((t) => h("p", { html: t }))), L.note && h("p", { class: "notebox", html: "<strong>Please note:</strong> " + L.note })),
      h("section", { class: "card" }, h("h2", null, "How much it brings"), h("p", { class: "caption" }, L.id === "flags" ? "Speedup by the options alone, geometric mean over all problems. Logarithmic axis, error bars: range over the separate runs. Click a row to see its options."
        : L.id === "myths" ? "Speedup compared with the normal solution, ×1 = no difference. Both sides are built with the same options, except for the compiler comparison. Logarithmic axis, error bars: range over the separate runs."
        : "Speedup compared with the normal solution, both built with the same options. Logarithmic axis, error bars: range over the separate runs. Click a row to see its code."), chart),
      h("section", { class: "card" }, h("h2", null, L.id === "flags" ? "Before and after" : "The change in the source code"), codeCap, code),
      h("div", { class: "grid-2" },
        h("section", { class: "card good" }, h("h2", null, "Use it"), h("ul", null, L.use.map((t) => h("li", { html: t })))),
        h("section", { class: "card bad" }, h("h2", null, L.id === "myths" ? "Better not" : "Leave it"), h("ul", null, L.avoid.map((t) => h("li", { html: t }))))),
      also.length && h("section", { class: "card" }, h("h2", null, "The same idea in other problems"), h("p", { class: "caption" }, "Tuned solutions that use it, with the smallest and largest speedup among the six languages. They often combine several ideas."),
        h("ul", { class: "also" }, also.map((x) => h("li", null, link(x.nr, x.problem, x.title), h("span", { class: "num muted" }, ` ${factor(x.lo)} – ${factor(x.hi)}`))))),
      quiz(L.quiz), pager(L.id),
    ].filter(Boolean));
    show();
    if (scene && !matchMedia("(prefers-reduced-motion: reduce)").matches) scene.play();
  }

  // ---------- start: all lessons as effort against gain ----------
  function effortChart() {
    const all = LESSONS.filter((L) => L.id !== "myths").flatMap((L) => LANGS.map((l) => ({ L, l, r: rowFor(L.id, l) }))).filter((x) => x.r);
    const maxX = Math.max(10, ...all.map((x) => x.r.changed)) * 1.06, lo = 0.9, hi = Math.max(10, ...all.map((x) => x.r.gain)) * 1.4;
    const X = (v) => 3 + (95 * v) / maxX, Y = (g) => 100 - (100 * Math.log(Math.max(g, lo) / lo)) / Math.log(hi / lo);
    const box = h("div", { class: "scatter" }, NICE.filter((t) => t >= 1 && t <= hi).map((t) => [h("i", { class: "sc-h", style: `top:${Y(t)}%` }), h("span", { class: "sc-y", style: `top:${Y(t)}%` }, "×" + t)]),
      [0, 10, 20, 30, 40, 50, 60].filter((t) => t < maxX).map((t) => h("span", { class: "sc-x", style: `left:${X(t)}%` }, String(t))));
    for (const x of all.sort((a, b) => (a.l === lang) - (b.l === lang))) {
      const on = x.l === lang;
      box.append(withTip(h("a", { href: "#/" + x.L.id, class: "sc-dot" + (on ? " on" : ""), "aria-label": `${x.L.title}, ${DATA.langs[x.l]}: ${factor(x.r.gain)}`, tabindex: on ? null : "-1", style: `left:${X(x.r.changed)}%;top:${Y(x.r.gain)}%` }, on ? String(number(x.L.id)) : ""),
        () => [h("div", { class: "tl" }, `${number(x.L.id)}. ${x.L.title}`), tipRow(factor(x.r.gain), DATA.langs[x.l]), tipRow(String(x.r.changed), "new or changed lines")]));
    }
    return h("div", { class: "scatter-wrap" }, h("div", { class: "sc-title" }, "Speedup (logarithmic)"), box, h("div", { class: "sc-title x" }, "Lines of code that are new or changed"));
  }
  function overviewTable() {
    const rows = LESSONS.filter((L) => L.id !== "myths").map((L) => ({ L, r: rowFor(L.id) })).filter((x) => x.r).sort((a, b) => b.r.gain - a.r.gain);
    return h("div", { class: "table-wrap" }, h("table", { class: "metrics" }, h("thead", null, h("tr", null, ["Lesson", "Speedup", "Range", "New or changed lines", "Lines before → after"].map((t, i) => h("th", { scope: "col", class: i ? "r" : null }, t)))),
      h("tbody", null, rows.map(({ L, r }) => h("tr", null, h("th", { scope: "row" }, h("a", { href: "#/" + L.id }, `${number(L.id)}. ${L.title}`)), h("td", { class: "r num" }, factor(r.gain)), h("td", { class: "r num muted" }, r.hi > r.lo ? `${factor(r.lo)} – ${factor(r.hi)}` : "–"),
        h("td", { class: "r num" }, String(r.changed)), h("td", { class: "r num" }, r.item ? `${r.item.linesBefore} → ${r.item.linesAfter}` : "unchanged"))))));
  }
  function start() {
    app.replaceChildren(
      h("div", { class: "page-head" }, h("div", null, h("h1", null, "Small changes, large speedups"),
        h("p", { class: "lead" }, "Which changes to the source code bring the most speed for the least effort? Every lesson shows one lever: what happens inside the computer, how the code changes and how much it brought when measured."))),
      langCtl(start),
      h("section", { class: "card" }, h("h2", null, `Effort and gain in ${DATA.langs[lang]}`), h("p", { class: "caption" }, "Every number is a lesson. The best levers are at the top left: much faster with few changed lines. Small dots are the other languages. Click a dot to open the lesson."), effortChart()),
      h("section", { class: "card" }, h("h2", null, "The levers, sorted by gain"), h("p", { class: "caption" }, "Best example of each lesson in your language. Range = over the separate runs."), overviewTable()),
      h("section", { class: "card" }, h("h2", null, "Three things to take away"), h("ol", { class: "prose" },
        h("li", null, h("strong", null, "A large gain does not need much code. "), "Some of the fastest versions are even shorter than the normal ones: the right data structure removes loops, branches and special cases."),
        h("li", null, h("strong", null, "Memory layout beats cleverness. "), "Data that lies next to each other in memory and is read in sequence is fast in every language."),
        h("li", null, h("strong", null, "Measure single changes. "), "Several well-known tips brought nothing here, see ", h("a", { href: "#/myths" }, "What did not help"), "."))),
      h("section", { class: "card" }, h("h2", null, "How it was measured"), h("p", { class: "prose" }, "Before and after always use the same compiler options (except in lesson 1, which is about them), the same inputs and the same machine (Intel i5-4258U, one thread). Only the time inside the solution counts, as the median of 5 separate process runs with 5 repetitions each. The factors belong to the inputs of these benchmarks and will differ in your program. The direction and the reason stay the same.")),
      pager("start"));
  }

  // ---------- cheat sheet ----------
  function sheet() {
    const order = [["Switch on the options", "flags"], ["Is there a formula or a library function?", "math", "builtins"], ["Can the work be skipped?", "skip"], ["Are the values from a small range? Count, index, use bits", "count", "table", "bitset"], ["Is the data next to each other in memory?", "contiguous", "tree", "block", "cache"], ["Only now: help the CPU", "branch", "ilp", "simd", "bitparallel"]];
    app.replaceChildren(
      h("div", { class: "page-head" }, h("div", null, h("h1", null, "Cheat sheet"), h("p", { class: "lead" }, "The order in which it is worth looking for speed. The effort grows from top to bottom."))),
      langCtl(sheet),
      h("section", { class: "card" }, h("ol", { class: "order" }, order.map(([t, ...ids]) => h("li", null, h("strong", null, t), h("ul", null, ids.map((id) => { const L = LESSONS.find((x) => x.id === id), r = rowFor(id); return h("li", null, h("a", { href: "#/" + id }, L.title), r && h("span", { class: "num muted" }, ` ${factor(r.gain)}`)); })))))),
      h("section", { class: "card" }, h("h2", null, "Questions to ask from the start"), h("ul", { class: "prose" }, [
        "What is the largest value that can occur? Below about 100,000, think of an array instead of a hash map or a sort.",
        "Is it only yes or no? Then think of bits.",
        "How many allocations happen in the hot loop? The best number is zero.",
        "Which if in the hot loop has a random answer?",
        "Does each step need the result of the previous one? Can I run several chains at once?",
        "Does the standard library already have this loop?",
        "Have I measured before and after, more than once?"].map((t) => h("li", null, t)))),
      h("section", { class: "card" }, h("h2", null, "How long does it take?"), h("p", { class: "caption" }, "Rough costs on the machine measured here (about 3 cycles per nanosecond)."),
        h("div", { class: "table-wrap" }, h("table", { class: "metrics" }, h("tbody", null, [["Addition, comparison, shift", "1 cycle, up to 4 at once"], ["SIMD instruction on 8 numbers", "1 cycle, up to 3 at once"], ["Load from L1 cache (32 KB)", "4 cycles"], ["Load from L2 cache (256 KB)", "12 cycles"], ["Wrongly guessed branch", "about 15 cycles"], ["Integer division", "about 25 cycles"], ["Load from L3 cache", "about 40 cycles"], ["Hash map lookup", "20 to 100 cycles, more if not in the cache"], ["Small allocation", "50 to 100 cycles, plus releasing it"], ["Load from main memory", "200 to 300 cycles"]].map(([a, b]) => h("tr", null, h("th", { scope: "row" }, a), h("td", null, b))))))),
      pager("sheet"));
  }

  // ---------- navigation ----------
  function drawNav(id) {
    let group = null;
    nav.replaceChildren(...PAGES.flatMap((p) => {
      const n = number(p.id), out = [];
      if (p.group && p.group !== group) out.push(h("div", { class: "nav-group" }, p.group));
      group = p.group || null;
      out.push(h("a", { href: "#/" + p.id, class: p.id === id ? "active" : "", "aria-current": p.id === id ? "page" : null }, h("span", { class: "nav-n" + (done.has(p.id) ? " done" : "") }, done.has(p.id) && p.id !== id ? "✓" : n || "•"), p.title));
      return out;
    }), h("div", { class: "nav-progress" }, `${LESSONS.filter((l) => done.has(l.id)).length} of ${LESSONS.length} lessons read`));
  }
  function render() {
    tip.hidden = true;
    const id = location.hash.replace(/^#\/?/, ""), page = PAGES.find((p) => p.id === id) || PAGES[0];
    done.add(page.id); store.set("done", [...done]);
    document.title = page.title + " – Learn tuning";
    drawNav(page.id);
    if (page.id === "start") start(); else if (page.id === "sheet") sheet(); else lesson(page);
  }
  addEventListener("hashchange", () => { render(); scrollTo(0, 0); });
  addEventListener("keydown", (e) => {
    if (e.target.closest("input, select, button, [tabindex='0']") || e.ctrlKey || e.metaKey || e.altKey) return;
    const id = location.hash.replace(/^#\/?/, "") || "start", i = PAGES.findIndex((p) => p.id === id) + (e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0);
    if (PAGES[i] && PAGES[i].id !== id) location.hash = "#/" + PAGES[i].id;
  });

  const themeBtn = document.getElementById("theme-btn"), themes = ["auto", "light", "dark"], root = document.documentElement;
  const setTheme = (t) => { if (t === "auto") delete root.dataset.theme; else root.dataset.theme = t; themeBtn.textContent = "Theme: " + t; };
  themeBtn.addEventListener("click", () => { const t = themes[(themes.indexOf(root.dataset.theme || "auto") + 1) % 3]; try { localStorage.setItem("lc-theme", t); } catch (e) { /* file:// */ } setTheme(t); });
  setTheme(root.dataset.theme || "auto");
  render();
})();
