public class Solution
{
    public TreeNode SortedArrayToBST(int[] nums)
    {
        return Build(nums, 0, nums.Length);
    }

    private static TreeNode Build(int[] nums, int lo, int hi)
    {
        if (lo == hi) return null;
        int mid = lo + (hi - lo) / 2;
        return new TreeNode(nums[mid], Build(nums, lo, mid), Build(nums, mid + 1, hi));
    }
}
