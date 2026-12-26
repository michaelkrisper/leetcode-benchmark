// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root Int32Array[] = __lc.flat($)
const depth = new Int32Array(1001); // 0 = no node
const sums = new Float64Array(1002); // sums[d]: sum of the first d nodes on the path to the current one

function pathSum(tree: Int32Array[], targetSum: number): number {
    const [val, left, right] = tree;
    let res = 0;
    depth[1] = 0;
    for (let i = 1; i < val.length; i++) {
        const d = depth[i], sum = sums[d] + val[i], start = sum - targetSum;
        for (let k = 0; k <= d; k++) if (sums[k] === start) res++;
        sums[d + 1] = sum;
        depth[left[i]] = d + 1;
        depth[right[i]] = d + 1;
    }
    return res;
}
