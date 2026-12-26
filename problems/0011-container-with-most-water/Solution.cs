public class Solution
{
    public int MaxArea(int[] height)
    {
        int lo = 0, hi = height.Length - 1;
        int best = 0;
        while (lo < hi)
        {
            int width = hi - lo;
            int h = height[lo] < height[hi] ? height[lo++] : height[hi--];
            best = Math.Max(best, h * width);
        }
        return best;
    }
}
