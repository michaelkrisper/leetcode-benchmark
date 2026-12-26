// @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
// @in nums Int32Array = Int32Array.from($)
// @out = __lc.tree($)
const first = new Int32Array(10001), size = new Int32Array(10001); // numbers of the subtree; 0 = no node

/** Returns val, left and right. */
function sortedArrayToBST(nums: Int32Array): Int32Array[] {
    const n = nums.length;
    const val = new Int32Array(n + 1), left = new Int32Array(n + 1), right = new Int32Array(n + 1);
    first[1] = 0;
    size[1] = n;
    for (let i = 1; i <= n; i++) {
        const from = first[i], smaller = size[i] >> 1, larger = size[i] - 1 - smaller;
        const l = smaller > 0 ? i + 1 : 0, r = larger > 0 ? i + 1 + smaller : 0;
        val[i] = nums[from + smaller];
        left[i] = l;
        right[i] = r;
        first[l] = from;
        size[l] = smaller;
        first[r] = from + smaller + 1;
        size[r] = larger;
    }
    return [val, left, right];
}
