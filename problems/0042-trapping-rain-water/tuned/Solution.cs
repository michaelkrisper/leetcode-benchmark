// @algo Works in blocks of 32 bars: if the whole block is below the current level, its water is just width * level - sum (SIMD), only blocks with a new maximum are walked bar by bar
using System.Numerics;

public class Solution
{
    public int Trap(int[] height)
    {
        int highest = Array.IndexOf(height, height.Max());
        return Side(height, 0, highest, 1) + Side(height, height.Length - 1, height.Length - 1 - highest, -1);
    }

    /// <summary>Water on the way to the highest bar: n bars from the start on, to the right (step 1) or to the left (step -1).</summary>
    static int Side(int[] height, int from, int n, int step)
    {
        const int Block = 32;
        int level = 0, water = 0;
        for (; n >= Block; n -= Block, from += step * Block)
        {
            int first = step > 0 ? from : from - Block + 1;
            var sums = Vector<int>.Zero;
            bool below = true;
            var levels = new Vector<int>(level);
            for (int i = first; i < first + Block; i += Vector<int>.Count)
            {
                var h = new Vector<int>(height, i);
                sums += h;
                below &= Vector.LessThanOrEqualAll(h, levels);
            }
            water -= Vector.Sum(sums);
            if (below)
            {
                water += Block * level;
                continue;
            }
            for (int i = 0; i < Block; i++)
            {
                level = Math.Max(level, height[from + i * step]);
                water += level;
            }
        }
        for (int i = 0; i < n; i++)
        {
            level = Math.Max(level, height[from + i * step]);
            water += level - height[from + i * step];
        }
        return water;
    }
}
