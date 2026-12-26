class Solution {
    public TreeNode sortedArrayToBST(int[] nums) {
        return build(nums, 0, nums.length);
    }

    private static TreeNode build(int[] nums, int lo, int hi) {
        if (lo == hi) return null;
        int mid = lo + (hi - lo) / 2;
        return new TreeNode(nums[mid], build(nums, lo, mid), build(nums, mid + 1, hi));
    }
}
