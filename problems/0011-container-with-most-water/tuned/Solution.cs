// @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area. The search for the next higher line runs in blocks with SIMD
public class Solution
{
    public int MaxArea(ReadOnlySpan<int> height)
    {
        int best = 0;
        while (height.Length > 1)
        {
            int low = Math.Min(height[0], height[^1]);
            best = Math.Max(best, low * (height.Length - 1));
            if (height[0] == low)
            {
                int next = height.IndexOfAnyExceptInRange(0, low);
                if (next < 0) break;
                height = height[next..];
            }
            else
            {
                height = height[..(height.LastIndexOfAnyExceptInRange(0, low) + 1)];
            }
        }
        return best;
    }
}
