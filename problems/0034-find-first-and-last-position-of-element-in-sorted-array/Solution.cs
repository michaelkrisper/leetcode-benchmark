public class Solution
{
    public int[] SearchRange(int[] nums, int target)
    {
        int first = LowerBound(nums, target);
        if (first == nums.Length || nums[first] != target) return [-1, -1];
        return [first, LowerBound(nums, target + 1) - 1];
    }

    private static int LowerBound(int[] nums, int target)
    {
        int lo = 0, hi = nums.Length;
        while (lo < hi)
        {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
