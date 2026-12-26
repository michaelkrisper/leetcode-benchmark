// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists Lists = toLists($)
// @out = toNodes($)

const LIM = 10000;
const counts = new Int32Array(2 * LIM + 1);

function toLists(lists) {
    let end = 0;
    const all = lists.map((l) => __lc.fromList(l));
    return { vals: Int32Array.from(all.flat()), ends: Int32Array.from(all, (l) => end += l.length) };
}

function toNodes(vals) {
    return __lc.toList(Array.from(vals));
}

function mergeKLists(lists) {
    const vals = lists.vals, res = new Int32Array(vals.length + 2);
    for (let i = 0; i < vals.length; i++) counts[vals[i] + LIM]++;
    let at = 0;
    for (let i = 0; i < counts.length; i++) {
        const count = counts[i], v = i - LIM;
        res[at] = v; // most values occur at most twice: no unpredictable loop
        res[at + 1] = v;
        for (let k = 2; k < count; k++) res[at + k] = v;
        at += count;
    }
    counts.fill(0);
    return res.subarray(0, at);
}
