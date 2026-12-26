"use strict";
// Animations of the learning module. Every scene is a simplified model on a simulated clock (cycles), not a measurement.
// scene: {title, height, costs: [cycles per frame], build(svg) -> render(k), note(k)}, k = number of finished frames
const SCENES = (() => {
  const W = 400;
  const svgEl = (parent, tag, attrs = {}, text) => {
    const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
    if (text != null) el.textContent = text;
    parent.append(el);
    return el;
  };
  const text = (p, x, y, t, cls = "", anchor = "middle") => svgEl(p, "text", { x, y, class: "a-t " + cls, "text-anchor": anchor }, t);
  /** Rectangle with a centered label; set(class, label). */
  function cell(p, x, y, w, h, label = "", cls = "") {
    const g = svgEl(p, "g", {}), r = svgEl(g, "rect", { x, y, width: w, height: h, rx: Math.min(4, w / 5) });
    const t = text(g, x + w / 2, y + h / 2 + 4, label);
    const set = (c, l) => { g.setAttribute("class", "a-cell " + c); if (l != null) t.textContent = l; };
    set(cls);
    return { set, x, y, w, h, cx: x + w / 2, cy: y + h / 2 };
  }
  const row = (p, labels, x, y, w, h, gap = 2) => labels.map((l, i) => cell(p, x + i * (w + gap), y, w, h, l));
  const range = (n) => Array.from({ length: n }, (_, i) => i);
  /** Frames as states: push(cost, state) */
  const recorder = () => { const states = [], costs = []; return { states, costs, push: (cost, s) => { costs.push(cost); states.push(s); } }; };

  // ---------- flags: C# compiles every method twice ----------
  function flags(tuned) {
    const calls = 48, slow = 30, costs = [], kind = [];
    if (tuned) costs.push(40);
    for (let i = 0; i < calls; i++) { const s = !tuned && i < slow; costs.push(s ? 6 : 1.5); kind.push(s); }
    return {
      title: tuned ? "Compiled fully right away" : "Default: quick code first", height: 170, costs,
      build(svg) {
        text(svg, 0, 14, "every square is one call of the method", "muted", "start");
        const cells = range(calls).map((i) => cell(svg, (i % 12) * 33, 28 + Math.floor(i / 12) * 33, 29, 29));
        return (k) => {
          const done = tuned ? k - 1 : k;
          cells.forEach((c, i) => c.set(i < done ? (kind[i] ? "hot" : "work") : i === done ? "now" : ""));
        };
      },
      note(k) {
        if (tuned) return k === 0 ? "Compiling with all optimizations: this takes a moment ..." : "... but then every call is fast.";
        return k < slow ? "Quickly compiled code without optimizations" : "Called often enough: now the optimized version runs";
      },
    };
  }

  // ---------- skip: container with most water ----------
  function skip(tuned) {
    const height = [4, 9, 2, 5, 3, 7, 1, 6, 2, 8, 3, 5, 1, 4, 6, 2, 10, 5];
    const { states, costs, push } = recorder();
    let lo = 0, hi = height.length - 1, areas = 0, best = 0;
    while (lo < hi) {
      const left = height[lo] < height[hi], h = Math.min(height[lo], height[hi]);
      areas++;
      best = Math.max(best, h * (hi - lo));
      push(tuned && areas > 1 ? 11 + 15 : 11, { lo, hi, h, areas, best });
      if (!tuned) { if (left) lo++; else hi--; continue; }
      while (lo < hi && height[lo] <= h) { lo++; push(1, { lo, hi, h: 0, areas, best }); }
      while (lo < hi && height[hi] <= h) { hi--; push(1, { lo, hi, h: 0, areas, best }); }
    }
    return {
      title: tuned ? "Skip lines that cannot win" : "One step at a time", height: 170, costs,
      build(svg) {
        const water = svgEl(svg, "rect", { class: "a-water" });
        const bars = height.map((v, i) => svgEl(svg, "rect", { x: 6 + i * 22, y: 130 - v * 12, width: 8, height: v * 12, rx: 2 }));
        const info = text(svg, 0, 160, "", "", "start");
        return (k) => {
          const s = states[Math.min(k, states.length - 1)];
          bars.forEach((b, i) => b.setAttribute("class", i === s.lo || i === s.hi ? "a-bar now" : i > s.lo && i < s.hi ? "a-bar" : "a-bar off"));
          for (const [a, v] of Object.entries({ x: 10 + s.lo * 22, y: 130 - s.h * 12, width: Math.max(0, (s.hi - s.lo) * 22), height: s.h * 12 })) water.setAttribute(a, v);
          info.textContent = `areas computed: ${s.areas} · best: ${s.best}`;
        };
      },
      note: (k) => { const s = states[Math.min(k, states.length - 1)]; return k >= states.length ? "Same result." : !tuned ? "Load, compare, only then the next position is known: every step waits" : s.h ? (s.areas > 1 ? "A higher line: the guess was wrong once, compute the area" : "Compute the area") : "Not higher can never be better: skip it. The CPU guesses this and works ahead"; },
    };
  }

  // ---------- math: unique paths ----------
  function math(tuned) {
    const m = 5, n = 9;
    if (tuned) {
      const lines = [];
      for (let i = 1, p = 1; i < m; i++) { const q = (p * (n - 1 + i)) / i; lines.push(`${p} · ${n - 1 + i} / ${i} = ${q}`); p = q; }
      return {
        title: "The formula", height: 170, costs: lines.map(() => 12),
        build(svg) {
          text(svg, 0, 16, `${m - 1} steps down among ${m + n - 2} steps in total`, "muted", "start");
          const t = lines.map((l, i) => text(svg, 20, 50 + i * 28, l, "big", "start"));
          return (k) => t.forEach((el, i) => el.setAttribute("class", "a-t big " + (i < k ? (i === lines.length - 1 ? "good" : "") : "hidden")));
        },
        note: (k) => k >= lines.length ? "Done: the size of the grid hardly matters." : "One multiplication and one division per row",
      };
    }
    const grid = range(m).map(() => Array(n).fill(1));
    for (let r = 1; r < m; r++) for (let c = 1; c < n; c++) grid[r][c] = grid[r - 1][c] + grid[r][c - 1];
    return {
      title: "Table: every cell once", height: 170, costs: range(m * n).map(() => 2),
      build(svg) {
        const cells = range(m * n).map((i) => cell(svg, (i % n) * 44, Math.floor(i / n) * 33, 41, 30));
        return (k) => cells.forEach((c, i) => c.set(i < k ? (i === m * n - 1 ? "work" : "done") : i === k ? "now" : "", i < k ? String(grid[Math.floor(i / n)][i % n]) : ""));
      },
      note: () => "Every cell needs the cell above and the one on the left",
    };
  }

  // ---------- count: k-th largest ----------
  function count(tuned) {
    const values = [6, 2, 9, 4, 7, 1, 8, 3, 9, 5, 2, 7, 4, 8], K = 4;
    const { states, costs, push } = recorder();
    if (tuned) {
      const counts = Array(10).fill(0);
      values.forEach((v, i) => { counts[v]++; push(1, { at: i, counts: counts.slice() }); });
      let k = K, v = 9;
      while (counts[v] < k) { push(1, { v, counts: counts.slice(), rest: k }); k -= counts[v--]; }
      push(1, { v, found: true, counts: counts.slice(), rest: k });
    } else {
      const a = values.slice(), target = a.length - K;
      let lo = 0, hi = a.length - 1;
      while (lo < hi) {
        const pivot = a[lo + ((hi - lo) >> 1)];
        let i = lo, j = hi;
        while (i <= j) {
          while (a[i] < pivot) { i++; push(1, { a: a.slice(), i, j, lo, hi, pivot }); }
          while (a[j] > pivot) { j--; push(1, { a: a.slice(), i, j, lo, hi, pivot }); }
          push(12, { a: a.slice(), i, j, lo, hi, pivot, stop: true });
          if (i <= j) { [a[i], a[j]] = [a[j], a[i]]; i++; j--; push(2, { a: a.slice(), i, j, lo, hi, pivot }); }
        }
        if (target <= j) hi = j; else if (target >= i) lo = i; else break;
      }
      push(1, { a: a.slice(), i: -1, j: -1, lo: target, hi: target, pivot: a[target], found: true });
    }
    return {
      title: tuned ? "Count how often each value occurs" : "Quickselect: move values around a pivot", height: 170, costs,
      build(svg) {
        const cells = row(svg, values.map(String), 0, tuned ? 0 : 40, 26, 26);
        if (!tuned) {
          const pi = text(svg, 0, 84, "i"), pj = text(svg, 0, 84, "j"), info = text(svg, 0, 24, "", "muted", "start");
          return (k) => {
            const s = k ? states[k - 1] : { a: values, i: 0, j: 13, lo: 0, hi: 13, pivot: "" };
            cells.forEach((c, x) => c.set(s.found ? (x === s.lo ? "work" : "off") : x < s.lo || x > s.hi ? "off" : x === s.i || x === s.j ? (s.stop ? "hot" : "now") : "", String(s.a[x])));
            info.textContent = s.found ? "" : `pivot: ${s.pivot}`;
            pi.setAttribute("x", s.i * 28 + 13); pj.setAttribute("x", s.j * 28 + 13);
            for (const p of [pi, pj]) p.setAttribute("class", "a-t " + (s.found ? "hidden" : ""));
          };
        }
        const bars = range(10).map((v) => svgEl(svg, "rect", { x: 10 + v * 38, width: 28, rx: 3 }));
        range(10).forEach((v) => text(svg, 24 + v * 38, 160, String(v)));
        return (k) => {
          const s = k ? states[k - 1] : { counts: Array(10).fill(0) };
          cells.forEach((c, x) => c.set(s.at === x ? "now" : k > x ? "off" : ""));
          bars.forEach((b, v) => { b.setAttribute("y", 144 - s.counts[v] * 28); b.setAttribute("height", s.counts[v] * 28); b.setAttribute("class", "a-bar " + (s.v === v ? (s.found ? "work" : "now") : s.v !== undefined && v > s.v ? "off" : "")); });
        };
      },
      note(k) {
        const s = states[Math.min(k, states.length) - 1] || {};
        if (s.found) return "The 4th largest value is 8.";
        if (tuned) return s.v !== undefined ? "Go down from the largest value until 4 values are passed" : "One addition per value, always the same work";
        return s.stop ? "When the inner loop ends is unpredictable: wrong guess" : "Compare, compare, swap: the values move around in memory";
      },
    };
  }

  // ---------- table: hash map or array ----------
  function table(tuned) {
    const keys = [42, 7, 42, 19, 88, 7, 42, 63, 19, 7], { states, costs, push } = recorder();
    if (tuned) {
      const counts = {};
      keys.forEach((key) => { counts[key] = (counts[key] || 0) + 1; push(2, { key, counts: { ...counts } }); });
    } else {
      const slots = Array(12).fill(null), hash = (x) => (x * 7 + 1) % 12;
      keys.forEach((key) => {
        let h = hash(key);
        push(8, { key, step: 0, h, slots: slots.map((s) => s && { ...s }) });
        while (slots[h] && slots[h].key !== key) { push(6, { key, step: 1, h, wrong: true, slots: slots.map((s) => s && { ...s }) }); h = (h + 1) % 12; }
        push(6, { key, step: 1, h, slots: slots.map((s) => s && { ...s }) });
        slots[h] = { key, n: slots[h] ? slots[h].n + 1 : 1 };
        push(2, { key, step: 2, h, slots: slots.map((s) => s && { ...s }) });
      });
    }
    return {
      title: tuned ? "Array: the value is the index" : "Hash map", height: 170, costs,
      build(svg) {
        const input = row(svg, keys.map(String), 0, 0, 37, 26);
        if (tuned) {
          const strip = range(100).map((i) => svgEl(svg, "rect", { x: i * 4, y: 90, width: 3.2, height: 34, rx: 1 }));
          const labels = [7, 19, 42, 63, 88].map((v) => [v, text(svg, v * 4 + 2, 142, String(v), "muted"), text(svg, v * 4 + 2, 82, "")]);
          const line = svgEl(svg, "line", { class: "a-line" });
          return (k) => {
            const s = k ? states[k - 1] : { counts: {} };
            input.forEach((c, i) => c.set(i === k - 1 ? "now" : i < k ? "off" : ""));
            strip.forEach((r, i) => r.setAttribute("class", "a-bar " + (i === s.key ? "now" : s.counts[i] ? "work" : "off")));
            labels.forEach(([v, , t]) => { t.textContent = s.counts[v] ? "×" + s.counts[v] : ""; });
            line.setAttribute("x1", (k - 1) * 39 + 18); line.setAttribute("y1", 28); line.setAttribute("x2", (s.key || 0) * 4 + 2); line.setAttribute("y2", 68);
            line.style.opacity = k ? 1 : 0;
          };
        }
        const info = text(svg, 0, 58, "", "", "start");
        const slots = range(12).map((i) => cell(svg, (i % 6) * 66, 74 + Math.floor(i / 6) * 48, 62, 42));
        return (k) => {
          const s = k ? states[k - 1] : { slots: Array(12).fill(null), h: -1 };
          const at = states.slice(0, k).filter((x) => x.step === 2).length;
          input.forEach((c, i) => c.set(i === at && k < states.length ? "now" : i < at ? "off" : ""));
          slots.forEach((c, i) => c.set(i === s.h && s.step > 0 ? (s.wrong ? "hot" : "now") : s.slots[i] ? "done" : "", s.slots[i] ? `${s.slots[i].key}: ×${s.slots[i].n}` : ""));
          info.textContent = s.key ? `hash(${s.key}) → slot ${s.h}` : "";
        };
      },
      note(k) {
        if (tuned) return "One addition at a known place: 1 instruction instead of about 30";
        const s = states[Math.min(k, states.length) - 1] || {};
        return ["Mix the bits of the key ...", s.wrong ? "Slot taken by another key: try the next one" : "... load the slot, compare the key ...", "... and count"][s.step ?? 0];
      },
    };
  }

  // ---------- bitset: subset sums ----------
  function bitset(tuned) {
    const nums = [1, 5, 3, 4], n = 16, { states, costs, push } = recorder();
    let sums = Array(n).fill(0); sums[0] = 1;
    const start = sums.slice();
    for (const x of nums) {
      if (tuned) {
        const moved = range(n).map((s) => (s >= x ? sums[s - x] : 0));
        push(2, { x, sums: sums.slice(), moved });
        sums = sums.map((v, i) => v | moved[i]);
        push(2, { x, sums: sums.slice(), moved, joined: true });
      } else {
        for (let s = n - 1; s >= x; s--) { if (sums[s - x]) sums[s] = 1; push(1.5, { x, s, sums: sums.slice() }); }
      }
    }
    return {
      title: tuned ? "Bit set: all sums in one shift" : "Bool table: one sum at a time", height: 170, costs,
      build(svg) {
        text(svg, 0, 14, "numbers 1, 5, 3, 4 · which sums from 0 to 15 are possible?", "muted", "start");
        const top = row(svg, range(n).map(String), 0, 32, 22.9, 26);
        const low = tuned && row(svg, range(n).map(() => ""), 0, 88, 22.9, 26), arc = !tuned && svgEl(svg, "path", { class: "a-line" });
        const info = text(svg, 0, 140, "", "", "start");
        return (k) => {
          const s = k ? states[k - 1] : { sums: start, moved: Array(n).fill(0) };
          top.forEach((c, i) => c.set(i === s.s ? "now" : !tuned && i === s.s - s.x ? "hot" : s.sums[i] ? "work" : ""));
          if (tuned) { low.forEach((c, i) => c.set(s.moved[i] ? "hot" : "")); info.textContent = s.x ? (s.joined ? "sums |= sums << " + s.x : `sums << ${s.x}`) : ""; }
          else {
            info.textContent = s.x ? `possible[${s.s}] |= possible[${s.s} - ${s.x}]` : "";
            const a = (s.s - s.x) * 24.9 + 11, b = s.s * 24.9 + 11;
            arc.setAttribute("d", s.x ? `M${a} 60 Q${(a + b) / 2} ${80 + (b - a) / 4} ${b} 60` : "");
          }
        };
      },
      note: (k) => tuned ? (states[Math.min(k, states.length) - 1]?.joined ? "OR keeps the old sums and adds the new ones" : "Adding x to all sums = shifting all bits by x. A real word holds 64 of them.") : "Look at one cell, write one cell, next",
    };
  }

  // ---------- bit-parallel LCS ----------
  function bitparallel(tuned) {
    const a = "logarithm", b = "algorithm", m = b.length, n = a.length;
    const dp = range(m + 1).map(() => Array(n + 1).fill(0));
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) dp[i][j] = b[i - 1] === a[j - 1] ? dp[i - 1][j - 1] + 1 : Math.max(dp[i - 1][j], dp[i][j - 1]);
    const costs = tuned ? range(m).map(() => 5) : range(m * n).map(() => 2);
    return {
      title: tuned ? "One addition per row" : "Cell by cell", height: 232, costs,
      build(svg) {
        [...a].forEach((c, j) => text(svg, 52 + j * 40, 14, c, "muted"));
        [...b].forEach((c, i) => text(svg, 14, 38 + i * 23, c, "muted"));
        const cells = range(m * n).map((x) => cell(svg, 33 + (x % n) * 40, 22 + Math.floor(x / n) * 23, 38, 21));
        return (k) => cells.forEach((c, x) => {
          const i = Math.floor(x / n) + 1, j = (x % n) + 1, grows = dp[i][j] - dp[i][j - 1], done = tuned ? i <= k : x < k, now = tuned ? i === k + 1 : x === k;
          c.set(now ? "now" : done ? (tuned ? (grows ? "work" : "") : "done") : "", done ? String(tuned ? grows : dp[i][j]) : "");
        });
      },
      note: (k) => tuned ? (k >= m ? "Count the ones in the last row: 7 common letters" : "Neighbors differ by 0 or 1, so one bit per cell is enough; the carry of an addition runs through the row") : "Every cell waits for its left neighbor: no parallel work possible",
    };
  }

  // ---------- memory helper: 6 cache lines of 8 cells ----------
  function memory(svg, y, lines = 6) {
    return range(lines).map((l) => {
      const frame = svgEl(svg, "rect", { x: (l % 2) * 202, y: y + Math.floor(l / 2) * 44, width: 196, height: 38, rx: 6 });
      const cells = range(8).map((i) => cell(svg, (l % 2) * 202 + 4 + i * 23.8, y + 6 + Math.floor(l / 2) * 44, 21.5, 26));
      return { cells, set: (c) => frame.setAttribute("class", "a-cacheline " + c) };
    });
  }

  // ---------- contiguous: palindrome list ----------
  function contiguous(tuned) {
    const vals = [3, 1, 4, 1, 5, 9, 9, 5, 1, 4, 1, 3], place = [18, 41, 5, 27, 34, 10, 46, 21, 2, 37, 13, 30];
    const costs = tuned ? [14, 4] : vals.map(() => 14);
    return {
      title: tuned ? "Array: neighbors arrive together" : "Linked list: every node somewhere else", height: 170, costs,
      build(svg) {
        text(svg, 0, 14, "memory, every frame is one cache line", "muted", "start");
        const mem = memory(svg, 26);
        return (k) => {
          mem.forEach((l, x) => {
            const used = tuned ? k > 0 && x < 2 : place.slice(0, k).some((p) => Math.floor(p / 8) === x);
            l.set(used ? "loaded" : "");
            l.cells.forEach((c, i) => {
              const at = x * 8 + i, idx = tuned ? at : place.indexOf(at), has = idx >= 0 && idx < 12;
              c.set(!has ? "" : tuned ? (k >= 2 ? "work" : k === 1 ? "now" : "done") : idx < k ? "work" : idx === k ? "hot" : "done", has ? String(vals[idx]) : "");
            });
          });
        };
      },
      note: (k) => tuned ? ["The first access loads 16 numbers at once, the next line is fetched ahead", "Both ends are known: compare 8 pairs with one instruction", "Finished, while the list has only just begun."][k] : k >= 12 ? "And this was only the first walk through the list." : "The address of the next node is only known once this one has arrived",
    };
  }

  // ---------- tree: diameter ----------
  const TREE = [null, [2, 8, 200, 18], [3, 6, 100, 50], [4, 5, 50, 82], [0, 0, 25, 114], [0, 0, 75, 114], [0, 7, 150, 82], [0, 0, 175, 114], [9, 10, 300, 50], [0, 0, 250, 82], [11, 12, 350, 82], [0, 0, 325, 114], [0, 0, 375, 114]];
  function tree(tuned) {
    const n = TREE.length - 1, height = Array(n + 1).fill(0), { states, costs, push } = recorder();
    for (let i = n; i > 0; i--) height[i] = Math.max(height[TREE[i][0]], height[TREE[i][1]]) + 1;
    if (tuned) for (let i = n; i > 0; i--) push(2, { now: i, done: range(n + 1).filter((x) => x >= i), stack: [] });
    else {
      const done = [], stack = [];
      const visit = (i) => {
        if (!i) return;
        stack.push(i);
        push(9, { now: i, down: true, done: done.slice(), stack: stack.slice() });
        visit(TREE[i][0]); visit(TREE[i][1]);
        done.push(i);
        push(5, { now: i, done: done.slice(), stack: stack.slice() });
        stack.pop();
      };
      visit(1);
    }
    return {
      title: tuned ? "Loop from the back of an array" : "Recursion over node objects", height: 176, costs,
      build(svg) {
        for (let i = 1; i <= n; i++) for (const c of TREE[i].slice(0, 2)) if (c) svgEl(svg, "line", { x1: TREE[i][2], y1: TREE[i][3], x2: TREE[c][2], y2: TREE[c][3], class: "a-edge" });
        const nodes = range(n).map((x) => { const [, , cx, cy] = TREE[x + 1]; const g = svgEl(svg, "g"); svgEl(g, "circle", { cx, cy, r: 12 }); return [g, text(g, cx, cy + 4, "")]; });
        const strip = tuned ? row(svg, range(n).map((i) => String(i + 1)), 2, 144, 31, 26) : null;
        const info = tuned ? null : text(svg, 0, 160, "", "", "start");
        return (k) => {
          const s = k ? states[k - 1] : { done: [], stack: [] };
          nodes.forEach(([g, t], x) => { const i = x + 1, d = s.done.includes(i); g.setAttribute("class", "a-cell " + (i === s.now && k < states.length ? (s.down ? "hot" : "now") : d ? "work" : "")); t.textContent = d ? String(height[i]) : ""; });
          if (strip) strip.forEach((c, x) => c.set(x + 1 === s.now ? "now" : s.done.includes(x + 1) ? "work" : ""));
          else info.textContent = s.stack.length ? "call stack: " + s.stack.join(" → ") : "";
        };
      },
      note: (k) => tuned ? "Children always come after their parent, so from the back both heights are already known" : (states[Math.min(k, states.length) - 1]?.down ?? true) ? "Call, save registers, load the node from anywhere in memory" : "Return with the height",
    };
  }

  // ---------- block: subsets ----------
  function block(tuned) {
    const nums = [1, 2, 3, 4], all = [""];
    for (const x of nums) all.push(...all.map((s) => s + x));
    const { states, costs, push } = recorder();
    if (tuned) { let size = 1; for (const x of nums) { push(3, { size, copied: true, x }); size *= 2; push(3, { size, x }); } }
    else { const order = []; const go = (i, s) => { order.push(s); for (let j = i; j < 4; j++) go(j + 1, s + nums[j]); }; go(0, ""); order.forEach((s, i) => push(12, { order: order.slice(0, i + 1) })); }
    const show = (s) => (s === "" ? "∅" : s);
    return {
      title: tuned ? "One block that doubles" : "One allocation per subset", height: 170, costs,
      build(svg) {
        if (tuned) {
          text(svg, 0, 14, "one block of memory", "muted", "start");
          const cells = range(16).map((i) => cell(svg, (i % 8) * 50, 26 + Math.floor(i / 8) * 40, 48, 34));
          return (k) => {
            const s = k ? states[k - 1] : { size: 1 };
            cells.forEach((c, i) => {
              const fresh = s.copied && i >= s.size && i < 2 * s.size, just = !s.copied && k && i >= s.size / 2 && i < s.size;
              c.set(fresh ? "hot" : just ? "now" : i < s.size ? "work" : "", fresh ? show(all[i - s.size]) : i < s.size ? show(all[i]) : "");
            });
          };
        }
        text(svg, 0, 14, "heap: every subset is an object with its own header", "muted", "start");
        const spot = [9, 26, 3, 17, 30, 12, 22, 6, 33, 14, 1, 24, 19, 34, 8, 28];
        const cells = range(36).map((i) => cell(svg, (i % 9) * 44.5, 26 + Math.floor(i / 9) * 36, 41, 31));
        return (k) => {
          const order = k ? states[k - 1].order : [];
          cells.forEach((c, i) => { const x = spot.indexOf(i); c.set(x >= 0 && x < order.length ? (x === order.length - 1 ? "now" : "work") : i % 5 === 0 ? "off" : "", x >= 0 && x < order.length ? show(order[x]) : ""); });
        };
      },
      note: (k) => { const s = states[Math.min(k, states.length) - 1]; return tuned ? (s?.copied ? "memcpy copies the finished half in one go" : s ? `append ${s.x} to every copy` : "Start with the empty subset") : "Find free memory, write a header, copy the numbers, later: garbage collection"; },
    };
  }

  // ---------- cache: find the duplicate ----------
  function cache(tuned) {
    const nums = [13, 22, 6, 37, 41, 9, 28, 3, 33, 18, 46, 1, 25, 7, 39, 20, 44, 11, 30, 5, 36, 15, 2, 42, 10, 31, 23, 47, 17, 8, 26, 34, 45, 12, 21, 4, 40, 27, 14, 35, 19, 43, 29, 38, 24, 16, 13, 32];
    const { states, costs, push } = recorder(), line = (i) => Math.floor(i / 8);
    if (tuned) {
      const seen = new Set();
      for (let i = 0; ; i++) { const dup = seen.has(nums[i]); seen.add(nums[i]); push(i % 8 === 0 && i < 8 ? 8 : 1.2, { at: [i], seen: new Set(seen), lines: [line(i)], dup }); if (dup) break; }
    } else {
      let hot = [];
      const touch = (i) => { const l = line(i), hit = hot.includes(l); hot = [l, ...hot.filter((x) => x !== l)].slice(0, 2); return hit ? 2 : 10; };
      let slow = 0, fast = 0;
      do { const c = touch(slow); slow = nums[slow]; const d = touch(fast), e = touch(nums[fast]); fast = nums[nums[fast]]; push(c + d + e, { at: [slow, fast], lines: hot.slice(), phase: 1 }); } while (slow !== fast);
      slow = 0;
      while (slow !== fast) { const c = touch(slow) + touch(fast); slow = nums[slow]; fast = nums[fast]; push(c, { at: [slow, fast], lines: hot.slice(), phase: 2 }); }
      states[states.length - 1].dup = true;
    }
    return {
      title: tuned ? "Straight through + a small bit set" : "Follow the values around a cycle", height: 196, costs,
      build(svg) {
        const mem = memory(svg, 0);
        mem.forEach((l, x) => l.cells.forEach((c, i) => c.set("", String(nums[x * 8 + i]))));
        const bits = tuned ? range(48).map((i) => svgEl(svg, "rect", { x: i * 8.3, y: 152, width: 7, height: 16, rx: 1.5 })) : null;
        text(svg, 0, 188, tuned ? "1 bit per number: 12 KB for 100,000 numbers, always in the L1 cache" : "orange frames: the few lines that are in the cache", "muted", "start");
        return (k) => {
          const s = k ? states[k - 1] : { at: [], lines: [], seen: new Set() };
          mem.forEach((l, x) => { l.set(s.lines.includes(x) ? "loaded" : ""); l.cells.forEach((c, i) => { const at = x * 8 + i; c.set(s.at.includes(at) ? (s.dup ? "work" : tuned ? "now" : "hot") : tuned && at < k ? "off" : ""); }); });
          if (bits) bits.forEach((b, i) => b.setAttribute("class", "a-bar " + (s.seen.has(i) ? "work" : "off")));
        };
      },
      note: (k) => { const s = states[Math.min(k, states.length) - 1] || {}; return s.dup ? "Found: 13 occurs twice." : tuned ? "The CPU sees the pattern and loads the next lines in advance" : "The next position is a random place in the array: usually a cache miss"; },
    };
  }

  // ---------- branch: valid parentheses ----------
  function branch(tuned) {
    const s = "([]{[()]})()[{}]{([])}((){})", open = [...s].map((c) => "([{".includes(c)), wrong = open.map((o, i) => i > 0 && o !== open[i - 1]);
    const costs = open.map((_, i) => (tuned ? 3 : 1 + (wrong[i] ? 14 : 0)));
    return {
      title: tuned ? "No question asked" : "if (opening) ... else ...", height: 176, costs,
      build(svg) {
        const cells = [...s].map((c, i) => cell(svg, (i % 14) * 28.4, Math.floor(i / 14) * 34, 26, 30, c));
        text(svg, 0, 92, "work already started in the CPU", "muted", "start");
        const pipe = row(svg, Array(8).fill(""), 0, 102, 48, 26);
        const info = text(svg, 0, 160, "", "", "start");
        return (k) => {
          cells.forEach((c, i) => c.set(i < k ? (!tuned && wrong[i] ? "hot" : "work") : i === k ? "now" : ""));
          const flushed = !tuned && k > 0 && wrong[k - 1];
          pipe.forEach((c, i) => { const nxt = s[k + Math.floor(i / 2)]; c.set(k >= s.length ? "" : flushed ? "hot" : "done", k >= s.length || !nxt ? "" : flushed ? "✗" : i % 2 ? "check " + nxt : "load " + nxt); });
          info.textContent = tuned ? "wrong guesses: 0" : `wrong guesses: ${wrong.slice(0, k).filter(Boolean).length}`;
        };
      },
      note: (k) => tuned ? "Always the same instructions: write the bracket, move the top by +1 or -1" : k > 0 && wrong[k - 1] ? "Guessed wrong: throw away all started work, begin again" : "The CPU guesses the answer and already works ahead",
    };
  }

  // ---------- ilp: four rows at once ----------
  function ilp(tuned) {
    const rows = 4, cols = 10, start = (r, c) => (tuned ? 2 * (r + c) : 2 * (r * cols + c)), total = start(rows - 1, cols - 1) + 2;
    return {
      title: tuned ? "Four rows side by side" : "One row after the other", height: 176, costs: range(total).map(() => 1),
      build(svg) {
        text(svg, 0, 14, "the 4 rows of the grid", "muted", "start");
        const grid = range(rows * cols).map((x) => cell(svg, (x % cols) * 39.5, 22 + Math.floor(x / cols) * 16, 37, 13));
        text(svg, 0, 106, "arithmetic units of the CPU, time runs to the right", "muted", "start");
        const step = 400 / 80, units = [];
        for (let u = 0; u < 4; u++) svgEl(svg, "line", { x1: 0, x2: 400, y1: 121 + u * 15, y2: 121 + u * 15, class: "a-edge" });
        for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) units.push([start(r, c), svgEl(svg, "rect", { x: start(r, c) * step + 0.5, y: 116 + (tuned ? r : 0) * 15, width: 2 * step - 1, height: 11, rx: 2 })]);
        return (k) => {
          grid.forEach((cl, x) => { const t = start(Math.floor(x / cols), x % cols); cl.set(k >= t + 2 ? "work" : k >= t && k < total ? "now" : ""); });
          units.forEach(([t, el]) => el.setAttribute("class", "a-bar " + (k > t ? "work" : "hidden")));
        };
      },
      note: () => tuned ? "While one row waits for its result, the other three compute" : "Each step needs the result of the previous one: 3 of 4 units have nothing to do",
    };
  }

  // ---------- simd: xor ----------
  function simd(tuned) {
    const n = 64, costs = tuned ? [2, 2, 2, 3] : range(n).map(() => 1);
    return {
      title: tuned ? "32 numbers per step" : "One number per step", height: 196, costs,
      build(svg) {
        const cells = range(n).map((i) => cell(svg, (i % 16) * 25, Math.floor(i / 16) * 24, 23, 21));
        text(svg, 0, 116, tuned ? "4 registers with 8 numbers each" : "1 register with 1 number", "muted", "start");
        const regs = tuned ? range(32).map((i) => cell(svg, (i % 8) * 49, 124 + Math.floor(i / 8) * 17, 47, 14)) : [cell(svg, 0, 124, 47, 14)];
        return (k) => {
          const done = tuned ? Math.min(64, k * 32) : k, size = tuned ? 32 : 1;
          cells.forEach((c, i) => c.set(i < done - (k && done < 64 ? size : 0) ? "off" : i < done ? "now" : ""));
          regs.forEach((r, i) => r.set(!k ? "" : tuned && k === 3 && i >= 8 ? "off" : tuned && k === 4 && i ? "off" : "work"));
        };
      },
      note: (k) => tuned ? ["Load 32 numbers", "XOR all 32 lanes with 4 instructions", "Everything read: fold 4 registers into one ...", "... and 8 lanes into one number", "Same result: XOR may be computed in any order."][k] : "Load, XOR, next: most of the wide register stays empty",
    };
  }

  // ---------- builtins: interpreter loop ----------
  function builtins(tuned) {
    const n = 10, ops = ["next", "unbox", "compute", "box", "store", "jump"], costs = tuned ? [12, ...range(n).map(() => 1.5)] : range(n * ops.length).map(() => 4);
    return {
      title: tuned ? "One call, the loop runs in C" : "Python loop", height: 150, costs,
      build(svg) {
        const cells = row(svg, range(n).map((i) => String(i + 1)), 0, 0, 37.5, 28);
        text(svg, 0, 56, tuned ? "machine code of the built-in function" : "steps of the interpreter for every single element", "muted", "start");
        const op = tuned ? [cell(svg, 0, 66, 128, 30, "check types once"), cell(svg, 134, 66, 128, 30, "tight C loop")] : row(svg, ops, 0, 66, 64, 30);
        return (k) => {
          const at = tuned ? k - 1 : Math.floor(k / ops.length), end = k >= costs.length;
          cells.forEach((c, i) => c.set(i < at || end ? "work" : i === at ? "now" : ""));
          op.forEach((c, i) => c.set(end ? "" : tuned ? (i === (k ? 1 : 0) ? "now" : "") : i === k % ops.length ? "hot" : ""));
        };
      },
      note: (k) => tuned ? (k ? "No bytecode, no type checks, no number objects in between" : "One call through the interpreter") : "Every bytecode is fetched, decoded, checked for types",
    };
  }

  // ---------- special: two hash functions ----------
  function special(tuned) {
    const keys = [42, 7, 19, 88, 63], ops = tuned ? 2 : 5, costs = range(keys.length * ops).map(() => (tuned ? 2 : 12));
    return {
      title: tuned ? "Multiply and rotate" : "SipHash, Rust's default", height: 150, costs,
      build(svg) {
        const top = row(svg, keys.map(String), 0, 0, 77, 28);
        text(svg, 0, 56, "steps per key", "muted", "start");
        const names = tuned ? ["multiply", "rotate"] : ["set up", "round 1", "round 2", "round 3", "round 4"];
        const op = names.map((t, i) => cell(svg, i * 79, 66, 77, 30, t));
        if (!tuned) text(svg, 0, 118, "14 instructions in every round", "muted", "start");
        return (k) => { const at = Math.floor(k / ops), end = k >= costs.length; top.forEach((c, i) => c.set(i < at || end ? "work" : i === at ? "now" : "")); op.forEach((c, i) => c.set(!end && i === k % ops ? (tuned ? "now" : "hot") : "")); };
      },
      note: () => tuned ? "Good enough when nobody attacks your table" : "Safe against attackers who choose the keys on purpose",
    };
  }

  const all = { flags, skip, math, count, table, bitset, bitparallel, contiguous, tree, block, cache, branch, ilp, simd, builtins, special };
  return Object.fromEntries(Object.entries(all).map(([k, f]) => [k, () => [f(false), f(true)]]));
})();

/** Player: both sides of a scene on one clock. h = DOM helper of the page. */
function player(h, sides) {
  const ends = sides.map((s) => { let t = 0; return s.costs.map((c) => (t += c)); });
  const total = Math.max(...ends.map((e) => e[e.length - 1]));
  let t = 0, playing = false, last = 0, speed = 1, raf = 0;
  const shown = sides.map(() => -1);
  const views = sides.map((s, i) => {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("viewBox", `-1 -1 402 ${s.height + 2}`);
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", s.title);
    const render = s.build(svg), clock = h("span", { class: "a-clock num" }), note = h("p", { class: "a-note" });
    return { svg, render, clock, note, el: h("div", { class: "a-side" }, h("div", { class: "a-head" }, h("span", { class: "tag " + (i ? "after" : "before") }, i ? "after" : "before"), h("strong", null, s.title), clock), svg, note) };
  });
  const playBtn = h("button", { type: "button", class: "btn", onclick: () => (playing ? pause() : play()) });
  const scrub = h("input", { type: "range", min: 0, max: 1000, value: 0, "aria-label": "Position in the animation" });
  scrub.addEventListener("input", () => { const to = (scrub.value / 1000) * total; pause(); t = to; draw(); });
  function draw() {
    sides.forEach((s, i) => {
      let k = 0;
      while (k < ends[i].length && ends[i][k] <= t + 1e-9) k++;
      const end = ends[i][ends[i].length - 1], over = k === ends[i].length;
      views[i].clock.textContent = over ? `✓ ${Math.round(end)} cycles` : `${Math.round(t)} cycles`;
      views[i].clock.classList.toggle("over", over);
      if (k !== shown[i]) { views[i].render(k); views[i].note.textContent = s.note(k); shown[i] = k; }
    });
    scrub.value = Math.round((t / total) * 1000);
    playBtn.textContent = playing ? "❚❚ Pause" : t >= total ? "↻ Again" : "▶ Play";
  }
  function loop(now) {
    if (!playing || !scrub.isConnected) { playing = false; return; }
    t = Math.min(total, t + ((now - last) / 1000) * speed * (total / 14));
    last = now;
    if (t >= total) playing = false;
    draw();
    if (playing) raf = requestAnimationFrame(loop);
  }
  function play() { if (t >= total) t = 0; playing = true; last = performance.now(); cancelAnimationFrame(raf); raf = requestAnimationFrame(loop); draw(); }
  function pause() { playing = false; cancelAnimationFrame(raf); draw(); }
  function step() { pause(); const next = Math.min(...ends.flat().filter((e) => e > t + 1e-9)); if (isFinite(next)) { t = next; draw(); } }
  const speeds = h("div", { class: "seg", role: "group", "aria-label": "Speed" }, [0.25, 1, 3].map((v) => h("button", { type: "button", "aria-pressed": String(v === 1), onclick: (e) => { speed = v; for (const b of e.target.parentNode.children) b.setAttribute("aria-pressed", String(b === e.target)); } }, v + "×")));
  const el = h("div", { class: "player" }, h("div", { class: "a-sides" }, views.map((v) => v.el)),
    h("div", { class: "a-controls" }, playBtn, h("button", { type: "button", class: "btn", onclick: step }, "Step"), scrub, speeds));
  draw();
  return { el, play };
}
