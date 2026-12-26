// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root Int32Array[] = __lc.flat($)
const low = new Float64Array(10001), high = new Float64Array(10001); // allowed values, exclusive; 0 = no node

function isValidBST(tree: Int32Array[]): boolean {
    const [vals, left, right] = tree;
    let ok = true;
    low[1] = -Infinity;
    high[1] = Infinity;
    for (let i = 1; i < vals.length; i++) {
        const val = vals[i], lo = low[i], hi = high[i], l = left[i], r = right[i];
        if (val <= lo || val >= hi) ok = false;
        low[l] = lo;
        high[l] = val;
        low[r] = val;
        high[r] = hi;
    }
    return ok;
}
