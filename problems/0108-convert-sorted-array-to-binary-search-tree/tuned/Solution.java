// @algo Builds the tree as three arrays with indices in preorder instead of single nodes; recursive, which was faster than the loop here
// @out int[][] = Lc.tree($)
class Solution {
    private int[] nums, val, left, right;

    /** Returns val, left and right. */
    public int[][] sortedArrayToBST(int[] nums) {
        int n = nums.length;
        this.nums = nums;
        val = new int[n + 1];
        left = new int[n + 1];
        right = new int[n + 1];
        build(1, 0, n);
        return new int[][] {val, left, right};
    }

    private void build(int at, int from, int size) {
        int smaller = size / 2, larger = size - 1 - smaller;
        val[at] = nums[from + smaller];
        if (smaller > 0) {
            left[at] = at + 1;
            build(at + 1, from, smaller);
        }
        if (larger > 0) {
            right[at] = at + 1 + smaller;
            build(at + 1 + smaller, from + smaller + 1, larger);
        }
    }
}
