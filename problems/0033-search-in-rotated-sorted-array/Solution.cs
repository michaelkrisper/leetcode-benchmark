public class Solution
{
    public int Search(int[] nums, int target)
    {
        int lo = 0, hi = nums.Length;
        while (lo < hi)
        {
            int mid = lo + (hi - lo) / 2;
            int x = nums[mid];
            if (x == target) return mid;
            if (nums[lo] <= x)  // left part is sorted
            {
                if (nums[lo] <= target && target < x) hi = mid;
                else lo = mid + 1;
            }
            else if (x < target && target <= nums[hi - 1])
            {
                lo = mid + 1;
            }
            else
            {
                hi = mid;
            }
        }
        return -1;
    }
}
