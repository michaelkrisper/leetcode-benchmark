// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root Int32Array[] = __lc.flat($)
const gain = new Int32Array(30001); // best path down from the node, at least 0; gain[0] = 0: no node

function maxPathSum(tree: Int32Array[]): number {
    const [val, left, right] = tree;
    let best = -Infinity;
    for (let i = val.length - 1; i > 0; i--) {
        const l = gain[left[i]], r = gain[right[i]], v = val[i];
        gain[i] = Math.max(0, v + Math.max(l, r));
        if (v + l + r > best) best = v + l + r;
    }
    return best;
}
