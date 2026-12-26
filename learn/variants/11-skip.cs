public class Solution
{
    public int MaxArea(int[] height)
    {
        int lo = 0, hi = height.Length - 1;
        int best = 0;
        while (lo < hi)
        {
            int width = hi - lo;
            int h = Math.Min(height[lo], height[hi]);
            best = Math.Max(best, h * width);
            while (lo < hi && height[lo] <= h) lo++;
            while (lo < hi && height[hi] <= h) hi--;
        }
        return best;
    }
}
