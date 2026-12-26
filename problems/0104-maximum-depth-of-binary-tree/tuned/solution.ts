// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root Int32Array[] = __lc.flat($)
const depth = new Int16Array(10001); // 0 = no node

function maxDepth(tree: Int32Array[]): number {
    const left = tree[1], right = tree[2];
    let best = 0;
    depth[1] = 1;
    for (let i = 1; i < left.length; i++) {
        const d = depth[i];
        if (d > best) best = d;
        depth[left[i]] = d + 1;
        depth[right[i]] = d + 1;
    }
    return best;
}
