public class Solution
{
    public int MaxSubArray(int[] nums)
    {
        int best = nums[0];
        int cur = 0;
        foreach (int x in nums)
        {
            cur = Math.Max(cur, 0) + x;
            best = Math.Max(best, cur);
        }
        return best;
    }
}
