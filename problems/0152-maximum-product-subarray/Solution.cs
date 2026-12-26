public class Solution
{
    public int MaxProduct(int[] nums)
    {
        int best = nums[0];
        int hi = 1, lo = 1;  // largest and smallest product of a subarray ending here
        foreach (int x in nums)
        {
            if (x < 0) (hi, lo) = (lo, hi);
            hi = Math.Max(x, hi * x);
            lo = Math.Min(x, lo * x);
            best = Math.Max(best, hi);
        }
        return best;
    }
}
