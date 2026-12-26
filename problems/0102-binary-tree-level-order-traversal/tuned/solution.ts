// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root Int32Array[] = __lc.flat($)
// @out = toLists($)
type Levels = { vals: Int32Array; ends: Int32Array }; // all levels one after the other, end of each level

const depth = new Int32Array(2001), start = new Int32Array(2002); // 0 = no node

function levelOrder(tree: Int32Array[]): Levels {
    const [val, left, right] = tree;
    let levels = 0;
    depth[1] = 0;
    for (let i = 1; i < val.length; i++) {
        const d = depth[i] + 1;
        start[d]++;
        if (d > levels) levels = d;
        depth[left[i]] = d;
        depth[right[i]] = d;
    }
    for (let d = 0; d < levels; d++) start[d + 1] += start[d];
    const vals = new Int32Array(val.length - 1), ends = start.slice(1, levels + 1);
    for (let i = 1; i < val.length; i++) vals[start[depth[i]]++] = val[i];
    start.fill(0, 0, levels + 1);
    return { vals, ends };
}

function toLists(l: Levels): number[][] {
    return Array.from(l.ends, (end, i) => Array.from(l.vals.subarray(i ? l.ends[i - 1] : 0, end)));
}
