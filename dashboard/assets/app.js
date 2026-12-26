"use strict";
(() => {
  const DATA = JSON.parse(document.getElementById("lc-data").textContent);
  const LANGS = DATA.langs;
  const LNAME = Object.fromEntries(LANGS.map((l) => [l.key, l.name]));
  const PROBLEMS = DATA.problems.slice().sort((a, b) => (a.num ?? 1e9) - (b.num ?? 1e9) || a.id.localeCompare(b.id));
  const app = document.getElementById("app");

  // Tracks: p.result and p.sources always belong to the chosen one.
  const TRACKS = {
    base: ["Normal", "Usual LeetCode solutions with the usual compiler options."],
    flags: ["Compiler options", "The same solutions, only with the best compiler and runtime options measured."],
    tuned: ["Tuned", "Solutions optimized by hand, with the same options. Input and output may use their own data types (the conversion is not timed), and the algorithms may differ between languages."],
  };
  let track = "base";
  for (const p of PROBLEMS) p.tracks = { base: { result: p.result, sources: p.sources }, ...p.tracks };
  const trackResult = (p, t) => (p.tracks[t] || {}).result || null;
  const tracksOf = (ps) => Object.keys(TRACKS).filter((t) => t === "base" || ps.some((p) => trackResult(p, t)));
  function setTrack(t) {
    track = t;
    for (const p of PROBLEMS) {
      p.result = trackResult(p, t);
      p.sources = (p.tracks[t] || {}).sources || (t === "tuned" ? {} : p.tracks.base.sources);
    }
  }
  function trackCtl(ps, refresh) {
    const ts = tracksOf(ps);
    return ts.length > 1 && h("div", { class: "filters" }, h("label", null, "Track",
      segCtl("Track", ts.map((t) => [t, TRACKS[t][0]]), track, (t) => { setTrack(t); refresh(); })),
      h("span", { class: "filter-count" }, TRACKS[track][1]));
  }

  const METRICS = {
    solve_ms: { label: "Solve time", unit: "ms", best: "fastest" },
    startup_ms: { label: "Startup time", unit: "ms", best: "fastest" },
    rss_mb: { label: "Peak RSS", unit: "MB", best: "most economical" },
  };
  const BIN_EDGES = [1.0000001, 1.5, 3, 10, 30];
  const BIN_LABELS = ["×1", "≤ 1.5×", "≤ 3×", "≤ 10×", "≤ 30×", "> 30×"];
  const DIFF_ORDER = { Easy: 0, Medium: 1, Hard: 2 };

  // ---------- DOM ----------
  function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        if (v == null || v === false) continue;
        if (k === "class") el.className = v;
        else if (k === "style") el.style.cssText = v;
        else if (k.startsWith("on") && typeof v === "function") el.addEventListener(k.slice(2), v);
        else el.setAttribute(k, v === true ? "" : String(v));
      }
    }
    add(el, kids);
    return el;
  }
  function add(el, kids) {
    for (const k of kids) {
      if (k == null || k === false || k === "") continue;
      if (Array.isArray(k)) add(el, k);
      else el.append(k instanceof Node ? k : String(k));
    }
  }

  // ---------- format ----------
  const NF = {};
  const nf = (o) => NF[JSON.stringify(o)] || (NF[JSON.stringify(o)] = new Intl.NumberFormat("en-US", o));
  const isNum = (v) => typeof v === "number" && isFinite(v);
  function fmt(v) {
    if (!isNum(v)) return "–";
    const a = Math.abs(v);
    if (a === 0) return "0";
    if (a < 1) return nf({ maximumSignificantDigits: 3 }).format(v);
    const d = a >= 1000 ? 0 : a >= 10 ? 1 : 2;
    return nf({ minimumFractionDigits: d, maximumFractionDigits: d }).format(v);
  }
  const fixed = (v, d) => (isNum(v) ? nf({ minimumFractionDigits: d, maximumFractionDigits: d }).format(v) : "–");
  const factor2 = (r) => (isNum(r) ? "×" + fixed(r, r >= 100 ? 0 : r >= 10 ? 1 : 2) : "–");
  const fmtFactor = (r) => (isNum(r) ? "×" + fixed(r, r >= 100 ? 0 : 1) : "–");
  function fmtDate(s) {
    const m = /^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2}))?/.exec(s || "");
    if (!m) return s || "";
    return `${m[1]}-${m[2]}-${m[3]}` + (m[4] ? `, ${m[4]}:${m[5]}` : "");
  }
  const shortMachine = (s) =>
    String(s).split(",")[0].replace(/\((R|TM)\)/g, "").replace(/\s+CPU\b/, "").replace(/\s+/g, " ").trim();

  // ---------- result helpers ----------
  function status(r) {
    if (!r) return "none";
    if (r.error) return "error";
    if (isNum(r.tests_total) && r.tests_passed !== r.tests_total) return "fail";
    return "ok";
  }
  const valid = (r) => status(r) === "ok";
  const testsText = (r) => (!r ? "–" : isNum(r.tests_total) ? `${r.tests_passed ?? 0}/${r.tests_total}` : r.error ? "Error" : "–");
  function bestOf(res, key, run = null) {
    let best = Infinity;
    for (const L of LANGS) {
      const r = res && res[L.key];
      if (valid(r) && isNum(r[key]) && r[key] > 0) best = Math.min(best, valueOf(r, key, run));
    }
    return best === Infinity ? null : best;
  }
  // ---------- uncertainty: the separate process runs behind each median ----------
  const samplesOf = (r, key) => { const s = r && r.samples && r.samples[key]; return s && s.length > 1 ? s : null; };
  function rangeOf(r, key) {
    const s = samplesOf(r, key);
    return s && { lo: Math.min(...s), hi: Math.max(...s) };
  }
  const relErr = (v, g) => (g && v > 0 ? Math.max(g.hi - v, v - g.lo) / v : null);
  const pmFmt = (e) => (e == null ? "" : e >= 1 ? `(up to ×${fixed(1 + e, 1)})` : `±${e < 0.001 ? "0.1" : fixed(e * 100, e < 0.0995 ? 1 : 0)} %`);
  const pmText = (r, key) => pmFmt(relErr(r && r[key], rangeOf(r, key)));
  const rangeText = (r, key) => { const g = rangeOf(r, key); return g ? `${fmt(g.lo)} – ${fmt(g.hi)}` : ""; };
  const rangeRow = (r, key, unit) => { const g = rangeOf(r, key); return g ? [[`${rangeText(r, key)} ${unit}`, `range of ${samplesOf(r, key).length} runs (${pmText(r, key)})`]] : []; };
  /** Overlapping ranges: the measurement cannot tell which one is better. */
  function tie(a, b, key) {
    const x = rangeOf(a, key), y = rangeOf(b, key);
    return !!(x && y && x.lo <= y.hi && y.lo <= x.hi);
  }
  const RUNS = Math.max(1, ...PROBLEMS.flatMap((p) => Object.values(p.tracks).flatMap((t) =>
    Object.values((t.result || {}).results || {}).map((r) => (samplesOf(r, "solve_ms") || []).length))));
  /** Value of run i, of the median if i is null or the run does not exist. */
  const valueOf = (r, key, i) => { const s = i == null ? null : samplesOf(r, key); return s && s[i] > 0 ? s[i] : r[key]; };
  /** f(null) with the range of f over the separate runs. */
  function spread(f) {
    const v = f(null), all = RUNS > 1 && v != null ? Array.from({ length: RUNS }, (_, i) => f(i)).filter((x) => x != null) : [];
    const lo = Math.min(v, ...all), hi = Math.max(v, ...all);
    return { v, g: hi > lo ? { lo, hi } : null }; // no difference at all: measured without separate runs
  }

  function bin(ratio) {
    for (let i = 0; i < BIN_EDGES.length; i++) if (ratio <= BIN_EDGES[i]) return i;
    return BIN_EDGES.length;
  }
  function loadInfo(R) {
    const L = R && R.load;
    return L && isNum(L.foreign) ? { foreign: L.foreign, high: !!L.suspect } : null;
  }
  const loadText = (li) => `${fixed(li.foreign, 2)} CPU cores used by other processes`;

  function stBadge(kind, text, title) {
    const ico = { ok: "✓", bad: "✗", warn: "!" }[kind];
    return h("span", { class: `st st-${kind}`, title, "aria-label": !text && title ? title : null },
      ico && h("span", { class: "st-ico", "aria-hidden": "true" }, ico), text);
  }
  const kpi = (label, value, sub) =>
    h("div", { class: "kpi" }, h("div", { class: "kpi-label" }, label), h("div", { class: "kpi-value" }, value),
      sub && h("div", { class: "kpi-sub" }, sub));

  // ---------- tooltip ----------
  const tip = document.getElementById("tip");
  let tipOwner = null;
  function tipPlace(x, y) {
    const r = tip.getBoundingClientRect();
    let left = x + 14, top = y + 14;
    if (left + r.width > innerWidth - 8) left = x - r.width - 14;
    if (top + r.height > innerHeight - 8) top = y - r.height - 14;
    tip.style.left = Math.max(8, left) + "px";
    tip.style.top = Math.max(8, top) + "px";
  }
  function tipShow(el, x, y) {
    if (!el._tip) return;
    tipOwner = el;
    tip.replaceChildren(...[].concat(el._tip()));
    tip.hidden = false;
    tipPlace(x, y);
  }
  function tipHide(el) {
    if (el && tipOwner !== el) return;
    tip.hidden = true;
    tipOwner = null;
  }
  function withTip(el, build) {
    el._tip = build;
    el.addEventListener("pointerenter", (e) => tipShow(el, e.clientX, e.clientY));
    el.addEventListener("pointermove", (e) => tipOwner === el && tipPlace(e.clientX, e.clientY));
    el.addEventListener("pointerleave", () => tipHide(el));
    el.addEventListener("focus", () => {
      const r = el.getBoundingClientRect();
      tipShow(el, Math.min(r.right, r.left + 160), r.bottom - 6);
    });
    el.addEventListener("blur", () => tipHide(el));
    return el;
  }
  // rows: [value, label, key?]  key: undefined = no line key, "" = series 1, "s2" = series 2
  const tipBody = (title, rows) => [
    h("div", { class: "tl", style: "margin-bottom:4px" }, title),
    ...rows.map(([v, l, key]) =>
      h("div", { class: "tr" }, key !== undefined && h("span", { class: "key" + (key ? " " + key : "") }),
        h("span", { class: "tv" }, v), h("span", { class: "tl" }, l))),
  ];
  addEventListener("scroll", () => tipHide(), { passive: true });

  // ---------- horizontal bar list (HTML) ----------
  // row: {name|nameNode, segs:[{v, cls}]|null, range: {lo, hi}, label, aria, tip, extras:[...]}; range = error bar
  function barList({ rows, max, heads }) {
    const longest = Math.max(5, ...rows.map((r) => (r.label || "").length));
    const reserve = Math.round(longest * 7.4 + 14);
    const extraN = heads ? heads.length - 2 : 0;
    const wrap = h("div", { class: "bars" + (extraN ? " with-extra" : "") });
    if (heads) heads.forEach((t, i) => wrap.append(h("div", { class: "colhead" + (i > 1 ? " r" : "") }, t)));
    for (const r of rows) {
      wrap.append(h("div", { class: "bar-name" }, r.nameNode || r.name));
      if (!r.segs) {
        wrap.append(h("div", { class: "bar-track" }, h("span", { class: "nodata" }, r.label || "no data")));
      } else {
        const total = r.segs.reduce((s, x) => s + Math.max(0, x.v), 0);
        const f = max > 0 ? total / max : 0;
        const fill = h("div", { class: "bar-fill", style: `width:calc((100% - ${reserve}px) * ${f.toFixed(5)})` });
        for (const s of r.segs) if (s.v > 0) fill.append(h("div", { class: "bar-seg" + (s.cls ? " " + s.cls : ""), style: `flex:${s.v} 1 0px` }));
        const pos = (v) => `calc((100% - ${reserve}px) * ${(max > 0 ? v / max : 0).toFixed(5)})`;
        const g = r.range;
        const track = h("div", { class: "bar-track", tabindex: "0", role: "img", "aria-label": r.aria },
          fill, g && h("span", { class: "whisker", style: `left:${pos(g.lo)};width:${pos(g.hi - g.lo)}` }),
          h("span", { class: "bar-value", style: g && g.hi > total ? `margin-left:calc(8px + ${pos(g.hi - total)})` : null }, r.label));
        if (r.tip) withTip(track, r.tip);
        wrap.append(track);
      }
      for (let i = 0; i < extraN; i++) wrap.append(h("div", { class: "extra" }, (r.extras || [])[i] ?? ""));
    }
    return wrap;
  }

  // ---------- violins (HTML + one SVG path per row) ----------
  const quantile = (s, q) => { const k = (s.length - 1) * q, i = Math.floor(k); return s[i] + ((s[i + 1] ?? s[i]) - s[i]) * (k - i); };
  /** Gaussian kernel density of the sorted values at n points between the smallest and the largest one. */
  function density(s, n = 64) {
    const mean = s.reduce((a, b) => a + b, 0) / s.length;
    const sd = Math.sqrt(s.reduce((a, b) => a + (b - mean) ** 2, 0) / Math.max(1, s.length - 1));
    const iqr = (quantile(s, .75) - quantile(s, .25)) / 1.34;
    const bw = 0.9 * (Math.min(sd, iqr || sd) || 1e-9) * s.length ** -0.2; // Silverman
    const lo = s[0], hi = s[s.length - 1];
    return Array.from({ length: n }, (_, i) => {
      const x = lo + (hi - lo) * i / (n - 1);
      return [x, s.reduce((a, v) => a + Math.exp(-0.5 * ((x - v) / bw) ** 2), 0) / (s.length * bw)];
    });
  }
  // row: {name, dots: [{v, href, aria, tip}], fmt, mid: text for the median}; scale maps values to the axis
  function violinList({ rows, scale, lo, hi, ticks, tickFmt }) {
    const H = 46, a = scale(lo), b = scale(hi);
    const pct = (v) => (100 * (scale(v) - a)) / (b - a);
    const grid = () => ticks.map((t) => h("i", { class: "vio-grid", style: `left:${pct(t)}%` }));
    const wrap = h("div", { class: "bars vio with-extra" });
    ["Language", "", "Median", "Middle half"].forEach((t, i) => wrap.append(h("div", { class: "colhead" + (i > 1 ? " r" : "") }, t)));
    for (const r of rows) {
      const s = r.dots.map((d) => d.v).sort((x, y) => x - y);
      const [q1, q2, q3] = [.25, .5, .75].map((q) => quantile(s, q));
      const track = h("div", { class: "vio-track" }, grid());
      const line = density(s.map(scale));
      const peak = Math.max(...line.map((d) => d[1]));
      const widthAt = (x) => { const k = (x - line[0][0]) / ((line[line.length - 1][0] - line[0][0]) || 1) * (line.length - 1); return line[Math.min(line.length - 1, Math.max(0, Math.round(k)))][1] / peak; };
      if (s[s.length - 1] > s[0]) {
        const px = (x) => ((100 * (x - a)) / (b - a)).toFixed(2), py = (d, sign) => (H / 2 + sign * (H / 2 - 2) * d / peak).toFixed(2);
        const path = "M" + line.map(([x, d]) => `${px(x)} ${py(d, -1)}`).join("L") + "L" + line.slice().reverse().map(([x, d]) => `${px(x)} ${py(d, 1)}`).join("L") + "Z";
        const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        svg.setAttribute("viewBox", `0 0 100 ${H}`);
        svg.setAttribute("preserveAspectRatio", "none");
        svg.setAttribute("aria-hidden", "true");
        const el = document.createElementNS("http://www.w3.org/2000/svg", "path");
        el.setAttribute("d", path);
        svg.append(el);
        track.append(svg);
      }
      track.append(h("i", { class: "vio-box", style: `left:${pct(q1)}%;width:${pct(q3) - pct(q1)}%` }), h("i", { class: "vio-med", style: `left:${pct(q2)}%` }));
      r.dots.forEach((d, i) => {
        // spread over the width of the violin; the golden ratio keeps neighbours apart
        const y = H / 2 + (((i * 0.618034) % 1) - 0.5) * 2 * (H / 2 - 7) * widthAt(scale(d.v));
        track.append(withTip(h(d.href ? "a" : "span", { class: "vio-dot", href: d.href, tabindex: d.href ? "-1" : null, "aria-label": d.aria, style: `left:${pct(d.v)}%;top:${y.toFixed(1)}px` }), d.tip));
      });
      wrap.append(h("div", { class: "bar-name" }, r.name), track,
        h("div", { class: "extra" }, r.mid ?? r.fmt(q2)), h("div", { class: "extra" }, `${r.fmt(q1)} – ${r.fmt(q3)}`));
    }
    wrap.append(h("div"), h("div", { class: "vio-axis" }, ticks.map((t) => h("span", { style: `left:${pct(t)}%` }, tickFmt(t)))), h("div"), h("div"));
    return wrap;
  }

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      const ta = h("textarea", { style: "position:fixed;top:0;left:0;opacity:0" });
      ta.value = text;
      document.body.append(ta);
      ta.select();
      let ok = false;
      try { ok = document.execCommand("copy"); } catch (e2) { ok = false; }
      ta.remove();
      return ok;
    }
  }

  // ---------- shared pieces ----------
  function loadBanner(li) {
    return h("div", { class: "banner", role: "note" },
      h("span", { class: "st st-warn" }, h("span", { class: "st-ico", "aria-hidden": "true" }, "!")),
      h("div", null,
        h("strong", null, "High system load during the measurement"),
        h("p", null, `${loadText(li)}, so the times may be distorted.`)));
  }

  function glossary() {
    const items = [
      ["Solve time", "solve_ms", "Pure computing time of the solution, summed over all benchmark cases (median of several repetitions and process runs), without process start, input and output. Rust solutions own their input according to the LeetCode signature, so freeing it counts there, except for trees."],
      ["Uncertainty", "samples", "Every value is measured in several separate process runs. Error bars and ranges go from the fastest to the slowest run, ± is the larger distance from the median. With 5 runs the true median lies within the range with a probability of 94 %. If the ranges of two languages overlap (≈), the measurement cannot tell which one is faster."],
      ["per case", "per_case_us", "Solve time divided by the number of benchmark cases, in microseconds."],
      ["Startup time", "startup_ms", "Process start with empty input: the cost of the runtime, interpreter or JIT before any computing starts."],
      ["Peak RSS", "rss_mb", "Highest memory use of the whole process, including the runtime."],
      ["Baseline", "base_rss_mb", "Peak RSS of the same program with 0 cases: what the runtime and the harness need."],
      ["Delta", "delta_rss_mb", "Peak RSS minus baseline ≈ memory caused by the actual work. Can be slightly negative because of measurement noise."],
      ["Factor", "", "Value divided by the best value of all languages for the same problem; ×1.0 is the best language."],
      ["Geo mean", "", "Geometric mean of the factors over all problems counted; single outliers distort it less than an arithmetic mean. Its range comes from computing it separately for the 1st, 2nd, ... run of every problem, so it shows the measurement noise, not how much the result depends on the choice of problems."],
      ["Build", "build_s", "Time to compile or transpile (– = no build step worth mentioning)."],
      ["Runs", "runs", "Number of process runs behind the median."],
      ["System load", "load", "CPU cores used by other processes during the measurement (median of the runs, highest value of all languages). Above 0.25 the times may be distorted."],
    ];
    return h("details", { class: "card gloss" },
      h("summary", null, "What do the metrics mean?"),
      h("dl", null, items.map(([t, k, d]) => [h("dt", null, t, k && h("code", null, k)), h("dd", null, d)])),
      h("p", null, "Smaller is always better. Best values, factors and means only include languages that passed all tests."));
  }

  function segCtl(label, options, current, onPick) {
    const wrap = h("div", { class: "seg", role: "group", "aria-label": label });
    for (const [val, text] of options) {
      const b = h("button", { type: "button", "aria-pressed": String(val === current) }, text);
      b.addEventListener("click", () => {
        for (const x of wrap.children) x.setAttribute("aria-pressed", String(x === b));
        onPick(val);
      });
      wrap.append(b);
    }
    return wrap;
  }

  // ---------- comparison of the tracks ----------
  const solveIn = (p, t, L, run) => { const r = ((trackResult(p, t) || {}).results || {})[L.key]; return valid(r) && r.solve_ms > 0 ? valueOf(r, "solve_ms", run) : null; };

  /** Normal, options, tuned side by side: one problem in ms, several as factor to the fastest normal solution. */
  function trackCard(ps) {
    const ts = tracksOf(ps);
    if (ts.length < 2) return null;
    const one = ps.length === 1 ? ps[0] : null;
    // only problems that have all shown tracks, otherwise the columns are not comparable
    const list = ps.filter((p) => ts.every((t) => trackResult(p, t)));
    if (!list.length) return null;
    const notes = (one && (one.tracks.tuned || {}).notes) || {};
    const value = (t, L, run) => {
      let sum = 0;
      for (const p of list) {
        const v = solveIn(p, t, L, run), best = one ? 1 : bestOf(p.tracks.base.result.results, "solve_ms", run);
        if (v == null || !best) return null;
        sum += Math.log(v / best);
      }
      return Math.exp(sum / list.length);
    };
    const last = ts[ts.length - 1];
    const gain = (L, run) => { const a = value(ts[0], L, run), b = value(last, L, run); return a && b ? a / b : null; };
    const withPm = ({ v, g }, text) => [text, g && h("small", { class: "pm" }, ` ${pmFmt(relErr(v, g))}`)];
    const rows = LANGS.map((L) => ({ L, s: ts.map((t) => spread((run) => value(t, L, run))), gain: spread((run) => gain(L, run)) }))
      .map((r) => ({ ...r, v: r.s.map((x) => x.v) }))
      .sort((a, b) => (a.v[ts.length - 1] ?? Infinity) - (b.v[ts.length - 1] ?? Infinity));
    const best = ts.map((_, i) => Math.min(...rows.map((r) => r.v[i] ?? Infinity)));
    return h("section", { class: "card" },
      h("div", { class: "card-head" }, h("h2", null, "Normal and tuned compared")),
      h("p", { class: "caption" }, one ? "Solve time in ms. " : `Geo mean over ${list.length} problems, as factor to the fastest normal solution. Values below 1 are faster than that. `,
        `Gain = ${TRACKS[ts[0]][0]} divided by ${TRACKS[last][0]}. ★ = best value of the column. ± = range over the separate runs.`),
      h("div", { class: "table-wrap" }, h("table", { class: "metrics" },
        h("thead", null, h("tr", null, h("th", { scope: "col" }, "Language"),
          ts.map((t) => h("th", { scope: "col", class: "r" }, TRACKS[t][0])), h("th", { scope: "col", class: "r" }, "Gain"),
          one && h("th", { scope: "col" }, "Tuned algorithm"))),
        h("tbody", null, rows.map(({ L, v, s, gain }) => h("tr", null, h("th", { scope: "row" }, L.name),
          v.map((x, i) => h("td", { class: "r num" + (x != null && x === best[i] ? " bestv" : "") }, withPm(s[i], one ? fmt(x) : fixed(x, 2)))),
          h("td", { class: "r num" }, gain.v ? withPm(gain, fmtFactor(gain.v)) : "–"),
          one && h("td", { class: "note" }, notes[L.key] || "–")))))));
  }

  // ---------- overview ----------
  const ov = { q: "", diff: "all", metric: "solve_ms", sortKey: "num", sortDir: 1 };

  function filtered() {
    const q = ov.q.trim().toLowerCase();
    return PROBLEMS.filter((p) => (track === "base" || p.result) && (ov.diff === "all" || p.difficulty === ov.diff)
      && (!q || `${p.title} ${p.id} ${p.name}`.toLowerCase().includes(q)));
  }

  function renderOverview() {
    document.title = "Overview – LeetCode benchmarks";
    const shown = PROBLEMS.filter((p) => track === "base" || p.result);
    const withRes = shown.filter((p) => p.result);
    let runs = 0, ok = 0, files = 0;
    for (const p of shown) {
      files += Object.keys(p.sources || {}).length;
      const res = (p.result && p.result.results) || {};
      for (const L of LANGS) if (res[L.key]) { runs++; if (valid(res[L.key])) ok++; }
    }
    const dates = withRes.map((p) => p.result.date).filter(Boolean).sort();
    const lastDate = dates[dates.length - 1];
    const lastP = withRes.find((p) => p.result.date === lastDate);
    const highLoad = withRes.filter((p) => (loadInfo(p.result) || {}).high);

    const parts = [
      h("div", { class: "page-head" }, h("div", null,
        h("h1", null, "Overview"),
        h("p", { class: "sub" }, `${shown.length} ${shown.length === 1 ? "problem" : "problems"} in ${LANGS.length} languages: solutions, tests, run time and memory at a glance.`))),
      trackCtl(PROBLEMS, renderOverview),
      h("div", { class: "kpis" },
        kpi("Problems", String(shown.length), `${withRes.length} of them measured`),
        kpi("Solutions", String(files), `files in ${LANGS.length} languages`),
        kpi("Test runs passed", [String(ok), h("small", null, `/ ${runs}`)],
          runs === 0 ? "no results yet" : ok === runs ? stBadge("ok", "all green") : stBadge("bad", `${runs - ok} failed`)),
        kpi("Last measurement", lastDate ? fmtDate(lastDate).replace(/,.*/, "") : "–",
          lastP ? `${fmtDate(lastDate).replace(/^[^,]*,\s*/, "")} · ${shortMachine(lastP.result.machine || "")}` : "no results yet")),
    ];
    if (highLoad.length) {
      parts.push(h("div", { class: "banner", role: "note" },
        h("span", { class: "st st-warn" }, h("span", { class: "st-ico", "aria-hidden": "true" }, "!")),
        h("div", null, h("strong", null, `High system load in ${highLoad.length} ${highLoad.length === 1 ? "measurement" : "measurements"}`),
          h("p", null, "Other processes used more than 0.25 CPU cores; the rows concerned are marked with !. Their times may be distorted."))));
    }

    const search = h("input", { type: "search", placeholder: "Search problems …", "aria-label": "Search problems", value: ov.q });
    search.addEventListener("input", () => { ov.q = search.value; update(); });
    const count = h("span", { class: "filter-count" });
    parts.push(h("div", { class: "filters" },
      search,
      h("label", null, "Difficulty", segCtl("Difficulty", [["all", "All"], ["Easy", "Easy"], ["Medium", "Medium"], ["Hard", "Hard"]], ov.diff, (v) => { ov.diff = v; update(); })),
      h("label", null, "Metric", segCtl("Metric", Object.entries(METRICS).map(([k, m]) => [k, m.label]), ov.metric, (v) => { ov.metric = v; update(); })),
      count));

    const aggTitle = h("h2");
    const aggCap = h("p", { class: "caption" });
    const aggBody = h("div");
    parts.push(h("section", { class: "card" }, h("div", { class: "card-head" }, aggTitle), aggCap, aggBody));

    const vioBody = h("div");
    const vioCard = h("section", { class: "card" }, h("div", { class: "card-head" }, h("h2", null, "Distribution over the problems")),
      h("p", { class: "caption" }, "Every dot is a problem: its factor to the best language, on a logarithmic axis. A wide spot means that many problems have this factor; the box covers the middle half, the line in it is the median. Click a dot to open the problem."), vioBody);
    parts.push(vioCard);

    if (track !== "base") parts.push(trackCard(shown));

    const matTitle = h("h2");
    const matCap = h("p", { class: "caption" });
    const matBody = h("div");
    parts.push(h("section", { class: "card" }, h("div", { class: "card-head" }, matTitle), matCap, matBody));
    parts.push(glossary());
    app.replaceChildren(...parts.filter(Boolean));

    function update() {
      const list = filtered();
      const M = METRICS[ov.metric];
      count.textContent = `${list.length} of ${shown.length} ${shown.length === 1 ? "problem" : "problems"}`;
      const agg = renderAgg(list, M);
      aggTitle.textContent = `Languages compared · ${M.label}`;
      aggCap.textContent = `Geometric mean of the factor to the ${M.best} language per problem (×1.0 = the best one in every problem), `
        + `over ${agg.n} measured ${agg.n === 1 ? "problem" : "problems"}. A shorter bar is better. Error bars: range over the separate runs.`;
      aggBody.replaceChildren(agg.el);
      vioCard.hidden = !agg.violins;
      if (agg.violins) vioBody.replaceChildren(agg.violins);
      matTitle.textContent = `All problems · ${M.label} in ${M.unit}`;
      matCap.textContent = "Color = factor to the best language of the problem, ★ = best value, ≈ = tie: the ranges of the runs overlap with the best one. "
        + "Click a row or cell for details and source code.";
      matBody.replaceChildren(renderMatrix(list, M, update));
    }
    update();
  }

  function renderAgg(list, M) {
    const key = ov.metric;
    const acc = Object.fromEntries(LANGS.map((L) => [L.key, { n: 0, wins: 0, tested: 0, passed: 0, dots: [] }]));
    const geoOf = (L, run) => {
      let sum = 0;
      for (const { p } of acc[L.key].dots) sum += Math.log(valueOf(p.result.results[L.key], key, run) / bestOf(p.result.results, key, run));
      return acc[L.key].n ? Math.exp(sum / acc[L.key].n) : null;
    };
    let n = 0;
    for (const p of list) {
      const res = p.result && p.result.results;
      if (!res) continue;
      for (const L of LANGS) if (res[L.key]) { acc[L.key].tested++; if (valid(res[L.key])) acc[L.key].passed++; }
      const best = bestOf(res, key);
      if (best == null) continue;
      n++;
      for (const L of LANGS) {
        const r = res[L.key];
        if (!valid(r) || !(r[key] > 0)) continue;
        const ratio = r[key] / best;
        acc[L.key].dots.push({ p, v: ratio });
        acc[L.key].n++;
        if (ratio <= BIN_EDGES[0]) acc[L.key].wins++;
      }
    }
    if (!n) return { n, el: h("p", { class: "empty-state" }, "No results for this selection.") };
    const rows = LANGS.map((L) => {
      const a = acc[L.key];
      const { v, g } = spread((run) => geoOf(L, run));
      return { L, a, geo: v, g };
    }).sort((x, y) => (x.geo ?? Infinity) - (y.geo ?? Infinity));
    const max = Math.max(...rows.map((r) => Math.max(r.geo || 0, r.g ? r.g.hi : 0)));
    const bars = barList({
      max,
      heads: ["Language", "Geo mean of the factor", "Best values", "Tests ok"],
      rows: rows.map(({ L, a, geo, g }) => ({
        name: L.name,
        segs: geo == null ? null : [{ v: geo }],
        range: g,
        label: geo == null ? "no data" : `${factor2(geo)}${g ? ` ${pmFmt(relErr(geo, g))}` : ""}`,
        aria: `${L.name}: ${factor2(geo)}, ${a.wins} best values, ${a.n} problems`,
        tip: () => tipBody(L.name, [
          [factor2(geo), `geo mean (${M.label})`, ""],
          ...(g ? [[`${factor2(g.lo)} – ${factor2(g.hi)}`, `range of ${RUNS} runs`]] : []),
          [String(a.wins), a.wins === 1 ? "best value" : "best values"],
          [String(a.n), a.n === 1 ? "problem counted" : "problems counted"],
        ]),
        extras: [String(a.wins), a.tested ? `${a.passed}/${a.tested}` : "–"],
      })),
    });
    const top = Math.max(1.5, ...rows.flatMap((r) => r.a.dots.map((d) => d.v)));
    const violins = violinList({
      rows: rows.filter((r) => r.a.n).map(({ L, a }) => ({
        name: L.name,
        dots: a.dots.map(({ p, v }) => ({
          v, href: `#/p/${encodeURIComponent(p.id)}/${L.key}`, aria: `${p.title}: ${fmtFactor(v)}`,
          tip: () => tipBody(p.title, [[fmtFactor(v), `${L.name}, factor to the ${M.best} language`, ""], [`${fmt(p.result.results[L.key][key])} ${M.unit}`, M.label]]),
        })),
        fmt: fmtFactor,
      })),
      scale: Math.log, lo: 1, hi: top * 1.05,
      ticks: [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000].filter((t) => t <= top), tickFmt: (t) => `×${t}`,
    });
    return { n, el: bars, violins };
  }

  function renderMatrix(list, M, refresh) {
    if (!list.length) return h("p", { class: "empty-state" }, "No problems match the filter.");
    const key = ov.metric;
    const rows = list.map((p) => {
      const res = (p.result && p.result.results) || {};
      return { p, res, best: bestOf(res, key) };
    });
    const sk = ov.sortKey;
    const val = ({ p, res }) => {
      if (sk === "num") return p.num ?? 1e9;
      if (sk === "title") return (p.name || p.title).toLowerCase();
      if (sk === "diff") return DIFF_ORDER[p.difficulty] ?? null;
      const r = res[sk];
      return r && valid(r) && isNum(r[key]) ? r[key] : null;
    };
    rows.sort((a, b) => {
      const va = val(a), vb = val(b);
      if (va == null || vb == null) return va == null && vb == null ? 0 : va == null ? 1 : -1;
      return (va < vb ? -1 : va > vb ? 1 : 0) * ov.sortDir;
    });

    const sortTh = (k, text, cls) => {
      const active = ov.sortKey === k;
      const b = h("button", { type: "button", class: "sort-btn", title: "Sort" }, text,
        h("span", { class: "arr", "aria-hidden": "true" }, active ? (ov.sortDir > 0 ? "▲" : "▼") : ""));
      b.addEventListener("click", () => {
        if (ov.sortKey === k) ov.sortDir *= -1;
        else { ov.sortKey = k; ov.sortDir = 1; }
        refresh();
      });
      return h("th", { class: cls, scope: "col", "aria-sort": active ? (ov.sortDir > 0 ? "ascending" : "descending") : null }, b);
    };

    const thead = h("thead", null, h("tr", null,
      sortTh("num", "Problem", "sticky"),
      sortTh("diff", "Level"),
      h("th", { scope: "col" }, "Tests"),
      LANGS.map((L) => sortTh(L.key, L.name, "lang"))));
    const tbody = h("tbody");
    for (const { p, res, best } of rows) {
      const li = loadInfo(p.result);
      const tr = h("tr");
      tr.append(h("th", { scope: "row", class: "sticky" },
        h("a", { href: `#/p/${encodeURIComponent(p.id)}`, title: p.title }, p.title),
        li && li.high && [" ", stBadge("warn", "", `High system load while measuring (${loadText(li)})`)]));
      tr.append(h("td", null, p.difficulty ? h("span", { class: `badge diff-${p.difficulty}` }, p.difficulty) : h("span", { class: "muted" }, "–")));
      tr.append(h("td", null, testsCell(p)));
      const bestR = LANGS.map((L) => res[L.key]).find((r) => valid(r) && r[key] === best);
      for (const L of LANGS) tr.append(matrixCell(p, L, res[L.key], best, bestR, M, key));
      tbody.append(tr);
    }
    const scale = h("div", { class: "scale" },
      h("span", null, `Factor to the ${M.best} language:`),
      BIN_LABELS.map((t, i) => h("span", { class: "chip" }, h("i", { style: `background:var(--seq-${i});box-shadow:inset 0 0 0 1px var(--border)` }), i === 0 ? `${t} ★` : t)),
      h("span", { class: "chip" }, stBadge("bad", "Tests failed")),
      h("span", { class: "chip" }, "≈ tie with the best"), h("span", { class: "chip" }, "– = not measured"));
    return h("div", null, scale, h("div", { class: "table-wrap" }, h("table", { class: "matrix" }, thead, tbody)));
  }

  function testsCell(p) {
    const res = p.result && p.result.results;
    if (!res) return h("span", { class: "muted" }, "–");
    const keys = LANGS.map((L) => L.key).filter((k) => res[k]);
    const okN = keys.filter((k) => valid(res[k])).length;
    if (!keys.length) return h("span", { class: "muted" }, "–");
    return okN === keys.length
      ? stBadge("ok", `${okN}/${keys.length}`, "All measured languages passed all tests")
      : stBadge("bad", `${okN}/${keys.length}`, "Errors in: " + keys.filter((k) => !valid(res[k])).map((k) => LNAME[k]).join(", "));
  }

  function matrixCell(p, L, r, best, bestR, M, key) {
    const href = `#/p/${encodeURIComponent(p.id)}/${L.key}`;
    const title = `${L.name} · ${p.title}`;
    const st = status(r);
    let a;
    if (!r) {
      const hasSrc = !!(p.sources && p.sources[L.key] != null);
      a = withTip(h("a", { href, class: "empty", "aria-label": `${L.name}: no data` }, "–"),
        () => tipBody(title, [["–", hasSrc ? "solution exists, not measured yet" : "no solution"]]));
    } else if (st !== "ok") {
      const label = st === "error" ? "Error" : testsText(r);
      a = withTip(h("a", { href, class: "failed", "aria-label": `${L.name}: ${label}` }, stBadge("bad", label)),
        () => tipBody(title, [
          [testsText(r), "tests passed"],
          ...(r.error ? [[String(r.error).split("\n")[0].slice(0, 90), ""]] : []),
        ]));
    } else if (!isNum(r[key])) {
      a = withTip(h("a", { href, class: "empty", "aria-label": `${L.name}: no value` }, "–"),
        () => tipBody(title, [[testsText(r), "tests passed, no benchmark values"]]));
    } else {
      const v = r[key];
      const ratio = best ? v / best : null;
      const isBest = ratio != null && ratio <= BIN_EDGES[0];
      const tied = !isBest && tie(r, bestR, key);
      const b = ratio == null ? 0 : bin(ratio);
      a = withTip(h("a", { href, class: `b${b}` + (isBest ? " best" : ""), "aria-label": `${L.name}: ${fmt(v)} ${M.unit}, ${fmtFactor(ratio)}` },
        isBest && h("span", { class: "star", "aria-hidden": "true" }, "★"), tied && h("span", { class: "star", "aria-hidden": "true" }, "≈"), fmt(v)),
        () => tipBody(title, [
          [`${fmt(v)} ${M.unit}`, M.label, ""],
          ...rangeRow(r, key, M.unit),
          ...(tied ? [["≈", "tie: overlaps with the best one"]] : []),
          [fmtFactor(ratio), isBest ? `${M.best} language` : `to the ${M.best} language`],
          [testsText(r), "tests passed"],
        ]));
    }
    return h("td", { class: "cell" }, a);
  }

  // ---------- detail ----------
  function renderDetail(id, langParam) {
    const idx = PROBLEMS.findIndex((p) => p.id === id);
    if (idx < 0) {
      document.title = "Not found – LeetCode benchmarks";
      app.replaceChildren(h("div", { class: "card empty-state" }, `Problem "${id}" not found. `, h("a", { href: "#/" }, "To the overview")));
      return;
    }
    const p = PROBLEMS[idx];
    if (!trackResult(p, track)) setTrack("base");
    const R = p.result, res = (R && R.results) || {};
    document.title = `${p.title} – LeetCode benchmarks`;
    const prev = PROBLEMS[idx - 1], next = PROBLEMS[idx + 1];
    const pagerLink = (q, text) => q ? h("a", { href: `#/p/${encodeURIComponent(q.id)}`, title: q.title }, text) : h("span", { "aria-disabled": "true" }, text);
    const li = loadInfo(R);
    const srcLink = h("a", { href: "#source" }, "To the source code ↓");
    srcLink.addEventListener("click", (e) => { e.preventDefault(); document.getElementById("source").scrollIntoView({ behavior: "smooth" }); });

    const parts = [
      h("div", { class: "crumbs" }, h("a", { href: "#/" }, "← Overview"),
        h("div", { class: "pager" }, pagerLink(prev, "‹ Previous"), pagerLink(next, "Next ›"))),
      h("div", { class: "page-head" }, h("div", { style: "min-width:0" },
        h("div", { class: "title-row" },
          h("h1", null, p.title),
          p.difficulty && h("span", { class: `badge diff-${p.difficulty}` }, p.difficulty),
          p.url && h("a", { class: "ext", href: p.url, target: "_blank", rel: "noopener noreferrer" }, "Open on LeetCode")),
        p.signature && h("div", { class: "sig" }, h("span", { class: "lbl" }, "Signature"), h("code", null, p.signature)),
        h("p", { class: "sub" },
          R ? `Measured on ${fmtDate(R.date) || "?"} · ${shortMachine(R.machine || "unknown machine")} · ` : "Not measured yet · ",
          srcLink))),
    ];
    parts.push(trackCtl([p], () => renderDetail(id, langParam)));
    if (li && li.high) parts.push(loadBanner(li));
    if (!R) {
      parts.push(h("section", { class: "card" }, h("h2", null, "No results yet"),
        h("p", { class: "caption", style: "margin-bottom:0" }, "There is no benchmark data for this problem yet. Create it with ",
          h("code", null, `./run.py ${p.id}`), ", then run ", h("code", null, "./dashboard.py"), " again.")));
    } else {
      parts.push(detailKpis(res));
      parts.push(trackCard([p]));
      parts.push(...detailCharts(R, res));
      parts.push(metricsTable(res));
      const errs = errorsCard(res);
      if (errs) parts.push(errs);
    }
    parts.push(sourceCard(p, langParam, res, R));
    if (R) parts.push(envCard(R, li));
    parts.push(glossary());
    app.replaceChildren(...parts.filter(Boolean));
  }

  function detailKpis(res) {
    const ok = LANGS.filter((L) => valid(res[L.key]));
    const tested = LANGS.filter((L) => res[L.key]);
    const by = (k) => ok.filter((L) => isNum(res[L.key][k])).sort((a, b) => res[a.key][k] - res[b.key][k]);
    const t = by("solve_ms"), m = by("rss_mb");
    const v = (L, k) => res[L.key][k];
    return h("div", { class: "kpis" },
      kpi("Fastest solution", t.length ? [t[0].name, h("small", null, `${fmt(v(t[0], "solve_ms"))} ms`)] : "–",
        t.length > 1 ? tie(res[t[1].key], res[t[0].key], "solve_ms") ? `tie with ${t[1].name}: ranges overlap` : `ahead of ${t[1].name} (${fmtFactor(v(t[1], "solve_ms") / v(t[0], "solve_ms"))})` : null),
      kpi("Spread of languages", t.length > 1 ? fmtFactor(v(t[t.length - 1], "solve_ms") / v(t[0], "solve_ms")) : "–",
        t.length > 1 ? `${t[t.length - 1].name} is the slowest` : null),
      kpi("Tests", [String(ok.length), h("small", null, `/ ${tested.length} languages`)],
        ok.length === tested.length ? stBadge("ok", "all passed") : stBadge("bad", `${tested.length - ok.length} with errors`)),
      kpi("Lowest memory", m.length ? [m[0].name, h("small", null, `${fmt(v(m[0], "rss_mb"))} MB`)] : "–", "Peak RSS of the whole process"));
  }

  const langLabel = (L, r) => (valid(r) ? L.name : [L.name, stBadge("bad", "", "Tests failed, so the value means little")]);

  function missingNote(res, have, what) {
    const miss = LANGS.filter((L) => !have.includes(L));
    if (!miss.length) return null;
    return h("p", { class: "caption", style: "margin:12px 0 0" }, `Without ${what}: ` + miss.map((L) => L.name + (res[L.key] && !valid(res[L.key]) ? " (error)" : "")).join(", "));
  }

  function metricCard(res, key, unit, title, caption, tipRows, cls) {
    const have = LANGS.filter((L) => res[L.key] && isNum(res[L.key][key])).sort((a, b) => res[a.key][key] - res[b.key][key]);
    const best = bestOf(res, key);
    const max = Math.max(0, ...have.map((L) => (rangeOf(res[L.key], key) || { hi: 0 }).hi), ...have.map((L) => res[L.key][key]));
    const chart = have.length
      ? barList({
        max,
        rows: have.map((L) => {
          const r = res[L.key], v = r[key];
          return {
            nameNode: langLabel(L, r), segs: [{ v }], range: rangeOf(r, key), label: `${fmt(v)} ${unit} ${pmText(r, key)}`.trim(),
            aria: `${L.name}: ${fmt(v)} ${unit} ${pmText(r, key)}`,
            tip: () => tipBody(L.name, tipRows(r, v, best)),
          };
        }),
      })
      : h("p", { class: "empty-state" }, "No values.");
    return h("section", { class: "card" + (cls ? " " + cls : "") }, h("h2", null, title), h("p", { class: "caption" }, caption), chart,
      missingNote(res, have, "value"));
  }

  function detailCharts(R, res) {
    const factorRow = (v, best) => [best ? fmtFactor(v / best) : "–", "to the fastest language"];
    const solve = metricCard(res, "solve_ms", "ms", "Solve time",
      `Pure computing time, summed over ${R.bench_cases ?? "all"} benchmark cases (median of ${R.reps ?? "?"} repetitions, median of ${R.runs ?? "?"} process runs). Shorter is better. Error bars: fastest to slowest run.`,
      (r, v, best) => [[`${fmt(v)} ms`, "total", ""], ...rangeRow(r, "solve_ms", "ms"), [`${fmt(r.per_case_us)} µs`, "per case"], factorRow(v, best)]);
    const startup = metricCard(res, "startup_ms", "ms", "Startup time",
      "Process start with empty input: runtime, interpreter, JIT. Error bars: fastest to slowest run.",
      (r, v, best) => [[`${fmt(v)} ms`, "startup time", ""], ...rangeRow(r, "startup_ms", "ms"), factorRow(v, best)]);

    const have = LANGS.filter((L) => res[L.key] && isNum(res[L.key].rss_mb)).sort((a, b) => res[a.key].rss_mb - res[b.key].rss_mb);
    const max = Math.max(0, ...have.map((L) => Math.max(res[L.key].rss_mb, res[L.key].base_rss_mb || 0, (rangeOf(res[L.key], "rss_mb") || { hi: 0 }).hi)));
    const mem = h("section", { class: "card" },
      h("h2", null, "Memory"),
      h("p", { class: "caption" }, "Peak RSS of the whole process = baseline (the same program with 0 cases) + delta caused by the actual work. Error bars: lowest to highest run."),
      h("div", { class: "legend" },
        h("span", null, h("i", { class: "sw" }), "Baseline"),
        h("span", null, h("i", { class: "sw s2" }), "Delta caused by the work")),
      have.length ? barList({
        max,
        rows: have.map((L) => {
          const r = res[L.key];
          const hasBase = isNum(r.base_rss_mb);
          const delta = isNum(r.delta_rss_mb) ? r.delta_rss_mb : hasBase ? r.rss_mb - r.base_rss_mb : 0;
          const base = hasBase ? Math.min(r.base_rss_mb, r.rss_mb) : r.rss_mb;
          return {
            nameNode: langLabel(L, r),
            segs: [{ v: base }, { v: Math.max(0, delta), cls: "s2" }],
            range: rangeOf(r, "rss_mb"),
            label: `${fmt(r.rss_mb)} MB ${pmText(r, "rss_mb")}`.trim(),
            aria: `${L.name}: peak ${fmt(r.rss_mb)} MB, baseline ${fmt(r.base_rss_mb)} MB, delta ${fmt(delta)} MB`,
            tip: () => tipBody(L.name, [
              [`${fmt(r.rss_mb)} MB`, "peak RSS"],
              ...rangeRow(r, "rss_mb", "MB"),
              [`${fmt(r.base_rss_mb)} MB`, "baseline", ""],
              [`${fmt(delta)} MB`, "delta", "s2"],
            ]),
          };
        }),
      }) : h("p", { class: "empty-state" }, "No values."),
      missingNote(res, have, "value"));
    return [solve, noiseCard(R, res), h("div", { class: "grid-2" }, startup, mem)];
  }

  /** Every single repetition as deviation from the language's own median. */
  function noiseCard(R, res) {
    const rows = LANGS.map((L) => ({ L, runs: ((res[L.key] || {}).samples || {}).rep_ms || [] })).filter((r) => r.runs.length > 1)
      .map(({ L, runs }) => {
        const med = quantile(runs.flat().sort((a, b) => a - b), .5);
        return { L, med, dots: runs.flatMap((reps, i) => reps.map((ms, k) => ({ ms, i, k, v: 100 * (ms / med - 1) }))) };
      });
    if (!rows.length) return null;
    const all = rows.flatMap((r) => r.dots.map((d) => d.v));
    const signed = (v) => `${v < 0 ? "−" : "+"}${fixed(Math.abs(v), Math.abs(v) < 9.95 ? 1 : 0)} %`;
    // single outliers would squeeze everything else: arrange the axis like a root, 0 stays in the middle of the scale
    const scale = (v) => Math.sign(v) * Math.sqrt(Math.abs(v));
    const lo = Math.min(-1, ...all), hi = Math.max(1, ...all);
    return h("section", { class: "card" }, h("h2", null, "Measurement noise"),
      h("p", { class: "caption" }, `Every dot is one repetition of the whole benchmark (${R.runs} runs with ${R.reps} repetitions each), as deviation from the median of the language. The narrower, the more reliable. Dots far to the right are often the first repetition of a run, before caches and JIT are warm. The axis is stretched around 0 (square root).`),
      violinList({
        rows: rows.map(({ L, med, dots }) => ({ name: L.name, fmt: signed, mid: `${fmt(med)} ms`, dots: dots.map((d) => ({
          v: d.v, aria: `${L.name}: ${signed(d.v)}`,
          tip: () => tipBody(`${L.name}, run ${d.i + 1}, repetition ${d.k + 1}`, [[signed(d.v), "from the median", ""], [`${fmt(d.ms)} ms`, "solve time"]]),
        })) })),
        scale, lo, hi, ticks: [-50, -20, -10, -5, -1, 0, 1, 5, 10, 20, 50, 100, 200, 500, 1000, 5000].filter((t) => t >= lo && t <= hi), tickFmt: (t) => `${t > 0 ? "+" : t < 0 ? "−" : ""}${Math.abs(t)} %`,
      }));
  }

  function metricsTable(res) {
    const cols = [
      ["solve_ms", "Solve time", "ms", true],
      ["pm", "±", "%", false],
      ["range", "Range", "ms", false],
      ["per_case_us", "per case", "µs", true],
      ["factor", "Factor", "", false],
      ["startup_ms", "Startup time", "ms", true],
      ["rss_mb", "Peak RSS", "MB", true],
      ["base_rss_mb", "Baseline", "MB", false],
      ["delta_rss_mb", "Delta", "MB", false],
      ["build_s", "Build", "s", false],
      ["runs", "Runs", "", false],
    ];
    const best = {};
    for (const [k, , , mark] of cols) {
      if (!mark) continue;
      const vals = LANGS.map((L) => res[L.key]).filter((r) => valid(r) && isNum(r[k])).map((r) => r[k]);
      if (vals.length > 1) best[k] = Math.min(...vals);
    }
    const bestSolve = bestOf(res, "solve_ms");
    const order = LANGS.slice().sort((a, b) => {
      const ra = res[a.key], rb = res[b.key];
      const va = ra && isNum(ra.solve_ms) ? ra.solve_ms + (valid(ra) ? 0 : 1e12) : Infinity;
      const vb = rb && isNum(rb.solve_ms) ? rb.solve_ms + (valid(rb) ? 0 : 1e12) : Infinity;
      return va - vb;
    });
    const tbody = h("tbody");
    for (const L of order) {
      const r = res[L.key];
      if (!r) {
        tbody.append(h("tr", { class: "nores" }, h("th", { scope: "row" }, L.name), h("td", { colspan: cols.length + 1 }, "no results")));
        continue;
      }
      const st = status(r);
      const cells = cols.map(([k]) => {
        let v = r[k], text;
        if (k === "factor") text = isNum(r.solve_ms) && bestSolve && valid(r) ? fmtFactor(r.solve_ms / bestSolve) : "–";
        else if (k === "pm") { const e = relErr(r.solve_ms, rangeOf(r, "solve_ms")); text = e == null ? "–" : fixed(e * 100, e < 0.0995 ? 1 : 0); }
        else if (k === "range") text = rangeText(r, "solve_ms") || "–";
        else if (k === "build_s") text = isNum(v) ? (v < 0.005 ? "–" : fixed(v, 2)) : "–";
        else text = k === "runs" && isNum(v) ? String(v) : fmt(v);
        const isBest = best[k] != null && valid(r) && v === best[k];
        return h("td", { class: "r num" + (isBest ? " bestv" : "") }, text);
      });
      tbody.append(h("tr", null,
        h("th", { scope: "row" }, L.name),
        h("td", null, st === "ok" ? stBadge("ok", testsText(r)) : stBadge("bad", st === "error" ? "Error" : testsText(r))),
        cells));
    }
    return h("section", { class: "card" },
      h("div", { class: "card-head" }, h("h2", null, "All values")),
      h("p", { class: "caption" }, "Sorted by solve time. ★ = best value of the column (among the languages that passed the tests). ± and range describe the solve time of the separate runs."),
      h("div", { class: "table-wrap" }, h("table", { class: "metrics" },
        h("thead", null, h("tr", null,
          h("th", { scope: "col" }, "Language"), h("th", { scope: "col" }, "Tests"),
          cols.map(([, t, u]) => h("th", { scope: "col", class: "r" }, u ? `${t} (${u})` : t)))),
        tbody)));
  }

  function errorsCard(res) {
    const bad = LANGS.filter((L) => res[L.key] && !valid(res[L.key]));
    if (!bad.length) return null;
    return h("section", { class: "card" }, h("h2", { style: "margin-bottom:12px" }, "Errors and failed tests"),
      h("ul", { class: "err-list" }, bad.map((L) => {
        const r = res[L.key];
        return h("li", null,
          h("div", null, h("strong", null, L.name), " ", stBadge("bad", status(r) === "error" ? "Error" : `${testsText(r)} tests passed`)),
          r.error && h("pre", null, String(r.error)));
      })));
  }

  function envCard(R, li) {
    const tc = R.toolchains || {};
    const tcLangs = LANGS.filter((L) => tc[L.key]);
    return h("section", { class: "card" }, h("h2", { style: "margin-bottom:12px" }, "Measurement environment"),
      h("dl", { class: "meta" },
        h("dt", null, "Measured on"), h("dd", null, fmtDate(R.date) || "–"),
        h("dt", null, "Machine"), h("dd", null, R.machine || "–"),
        h("dt", null, "Benchmark"), h("dd", null,
          `${R.bench_cases ?? "?"} cases · solve time = median of ${R.reps ?? "?"} repetitions (summed over all cases) · median of ${R.runs ?? "?"} process runs`),
        li && [h("dt", null, "System load"), h("dd", null, li.high
          ? stBadge("warn", `${loadText(li)} – high`)
          : stBadge("ok", `${loadText(li)} – quiet`))],
        tcLangs.length && [h("dt", null, "Toolchains"), h("dd", null,
          h("div", { class: "tc", style: "margin-top:0" }, tcLangs.map((L) => [h("span", null, L.name), h("span", { class: "mono" },
            tc[L.key] + ((R.options || {})[L.key] ? ` · ${R.options[L.key]}` : ""))])))]));
  }

  // ---------- source viewer ----------
  let showHarness = false;

  function sourceCard(p, langParam, res, R) {
    const avail = LANGS.filter((L) => p.sources && p.sources[L.key] != null);
    const card = h("section", { class: "card", id: "source" }, h("div", { class: "src-head" }, h("h2", null, "Source code")));
    if (!avail.length) {
      card.append(h("p", { class: "empty-state" }, "No solution files found."));
      return card;
    }
    let cur = avail.find((L) => L.key === langParam) || avail[0];
    const tabs = h("div", { class: "tabs", role: "tablist", "aria-label": "Language" });
    const panel = h("div", { role: "tabpanel" });
    const btns = avail.map((L) => {
      const r = res[L.key];
      const b = h("button", { type: "button", class: "tab", role: "tab", "aria-selected": String(L === cur), tabindex: L === cur ? "0" : "-1" },
        L.name, r && !valid(r) && h("span", { class: "st st-bad", title: "Tests failed" }, h("span", { class: "st-ico", "aria-hidden": "true" }, "✗")));
      b.addEventListener("click", () => select(L, true));
      return b;
    });
    tabs.addEventListener("keydown", (e) => {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      const i = avail.indexOf(cur);
      const j = (i + (e.key === "ArrowRight" ? 1 : -1) + avail.length) % avail.length;
      select(avail[j], true);
      btns[j].focus();
      e.preventDefault();
    });
    function select(L, user) {
      cur = L;
      btns.forEach((b, i) => {
        const on = avail[i] === L;
        b.setAttribute("aria-selected", String(on));
        b.tabIndex = on ? 0 : -1;
      });
      panel.replaceChildren(...codeView(p, L, R));
      if (user) history.replaceState(null, "", `#/p/${encodeURIComponent(p.id)}/${L.key}`);
    }
    tabs.append(...btns);
    card.append(tabs, panel);
    const missing = LANGS.filter((L) => !avail.includes(L));
    if (missing.length) card.append(h("p", { class: "caption", style: "margin:10px 0 0" }, "No solution for: " + missing.map((L) => L.name).join(", ")));
    select(cur, false);
    return card;
  }

  function codeView(p, L, R) {
    const src = p.sources[L.key].replace(/\r\n?/g, "\n").replace(/\s+$/, "");
    const raw = src.split("\n");
    const html = highlight(src, L.key);
    const hStart = raw.findIndex((l) => l.includes("---- harness"));
    let solEnd = raw.length;
    if (hStart >= 0) {
      solEnd = hStart;
      while (solEnd > 0 && raw[solEnd - 1].trim() === "") solEnd--;
    }
    const pre = h("pre", { class: "code" + (showHarness ? " show-harness" : ""), tabindex: "0", "aria-label": `Source code ${L.name}` });
    const code = h("code");
    code.innerHTML = html.map((line, i) => `<span class="line${i >= solEnd ? " harness" : ""}"><span class="lc">${line}</span></span>`).join("");
    pre.append(code);

    const tcv = R && R.toolchains && R.toolchains[L.key];
    const info = h("span", null, h("span", { class: "mono" }, L.file), ` · ${solEnd} lines`,
      hStart >= 0 ? ` (+ ${raw.length - hStart} lines of harness)` : "", tcv ? ` · ${tcv}` : "");
    const copyBtn = h("button", { type: "button", class: "btn", title: "Copy the code shown to the clipboard" }, "Copy");
    copyBtn.addEventListener("click", async () => {
      const text = (showHarness ? raw : raw.slice(0, solEnd)).join("\n") + "\n";
      const ok = await copyText(text);
      copyBtn.textContent = ok ? "✓ Copied" : "Copying failed";
      copyBtn.classList.toggle("copied", ok);
      setTimeout(() => { copyBtn.textContent = "Copy"; copyBtn.classList.remove("copied"); }, 1600);
    });
    const out = [h("div", { class: "src-bar" }, info, h("div", { class: "src-actions" }, copyBtn)), pre];
    if (hStart >= 0) {
      const n = raw.length - hStart;
      const toggle = h("button", { type: "button", class: "harness-toggle" });
      const sync = () => {
        toggle.textContent = showHarness
          ? "▾ Hide test harness"
          : `▸ Show test harness (${n} lines, not part of the LeetCode submission)`;
        toggle.setAttribute("aria-expanded", String(showHarness));
        pre.classList.toggle("show-harness", showHarness);
      };
      toggle.addEventListener("click", () => { showHarness = !showHarness; sync(); });
      sync();
      out.push(toggle);
    }
    return out;
  }

  // ---------- router, theme, chrome ----------
  const jump = document.getElementById("jump");
  const navOverview = document.getElementById("nav-overview");
  jump.append(h("option", { value: "" }, "Open problem …"), ...PROBLEMS.map((p) => h("option", { value: p.id }, p.title)));
  jump.addEventListener("change", () => { location.hash = jump.value ? `#/p/${encodeURIComponent(jump.value)}` : "#/"; });

  const scrollMem = {};
  let curKey = null;
  function route() {
    tipHide();
    const parts = location.hash.replace(/^#\/?/, "").split("/").map((s) => { try { return decodeURIComponent(s); } catch (e) { return s; } });
    const isDetail = parts[0] === "p" && !!parts[1];
    const key = isDetail ? "p/" + parts[1] : "overview";
    if (curKey) scrollMem[curKey] = scrollY;
    if (isDetail) renderDetail(parts[1], parts[2]);
    else renderOverview();
    navOverview.classList.toggle("active", !isDetail);
    jump.value = isDetail ? parts[1] : "";
    scrollTo(0, key === "overview" ? scrollMem[key] || 0 : 0);
    curKey = key;
  }
  addEventListener("hashchange", route);

  const themeBtn = document.getElementById("theme-btn");
  const THEMES = { auto: "Theme: auto", light: "Theme: light", dark: "Theme: dark" };
  function setTheme(t, save) {
    if (t === "auto") delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = t;
    if (save) try { localStorage.setItem("lc-theme", t); } catch (e) { /* file:// without storage */ }
    themeBtn.textContent = THEMES[t];
  }
  themeBtn.addEventListener("click", () => {
    const order = ["auto", "light", "dark"];
    const cur = document.documentElement.dataset.theme || "auto";
    setTheme(order[(order.indexOf(cur) + 1) % order.length], true);
  });
  setTheme(document.documentElement.dataset.theme || "auto", false);

  document.getElementById("foot").textContent =
    `Generated on ${fmtDate(DATA.generated)} by dashboard.py from problems/ and results/.`;
  route();
})();
