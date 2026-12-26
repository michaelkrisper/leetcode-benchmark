public class Solution
{
    public int Trap(int[] height)
    {
        int lo = 0, hi = height.Length - 1;
        int maxLo = 0, maxHi = 0, water = 0;
        while (lo < hi)
        {
            if (height[lo] < height[hi])
            {
                maxLo = Math.Max(maxLo, height[lo]);
                water += maxLo - height[lo++];
            }
            else
            {
                maxHi = Math.Max(maxHi, height[hi]);
                water += maxHi - height[hi--];
            }
        }
        return water;
    }
}
