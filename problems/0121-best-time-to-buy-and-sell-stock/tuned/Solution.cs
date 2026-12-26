// @algo Checks blocks of 512 days with SIMD for a better profit; almost all are skipped
using System.Runtime.InteropServices;
using System.Runtime.Intrinsics;

public class Solution
{
    public int MaxProfit(ReadOnlySpan<int> prices)
    {
        int low = int.MaxValue / 2, best = 0;
        for (; prices.Length >= 512; prices = prices[512..])
        {
            var lows = Vector256<int>.AllBitsSet >>> 1;
            var highs = Vector256<int>.Zero;
            foreach (var p in MemoryMarshal.Cast<int, Vector256<int>>(prices[..512]))
            {
                lows = Vector256.Min(lows, p);
                highs = Vector256.Max(highs, p);
            }
            int blockLow = int.MaxValue, high = 0;
            for (int i = 0; i < 8; i++)
            {
                blockLow = Math.Min(blockLow, lows[i]);
                high = Math.Max(high, highs[i]);
            }
            if (high - Math.Min(low, blockLow) > best) best = Scan(prices[..512], low, best);
            low = Math.Min(low, blockLow);
        }
        return Scan(prices, low, best);
    }

    static int Scan(ReadOnlySpan<int> prices, int low, int best)
    {
        foreach (int p in prices)
        {
            low = Math.Min(low, p);
            best = Math.Max(best, p - low);
        }
        return best;
    }
}
