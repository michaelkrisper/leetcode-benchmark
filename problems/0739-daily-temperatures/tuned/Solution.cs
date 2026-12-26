// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
using System.Numerics;

public class Solution
{
    public int[] DailyTemperatures(int[] temperatures)
    {
        Span<int> day = stackalloc int[72]; // next day with each temperature - 30; place 71: no warmer day
        ulong low = 0, high = 1UL << 71 - 64; // temperatures that a day before could be waiting for
        var res = new int[temperatures.Length];
        for (int i = temperatures.Length - 1; i >= 0; i--)
        {
            int t = temperatures[i] - 30;
            day[71] = i;
            if (t < 64)
            {
                low &= ~1UL << t;
                res[i] = day[low != 0 ? BitOperations.TrailingZeroCount(low) : 64 + BitOperations.TrailingZeroCount(high)] - i;
                low |= 1UL << t;
            }
            else
            {
                low = 0;
                high &= ~1UL << t;
                res[i] = day[64 + BitOperations.TrailingZeroCount(high)] - i;
                high |= 1UL << t;
            }
            day[t] = i;
        }
        return res;
    }
}
