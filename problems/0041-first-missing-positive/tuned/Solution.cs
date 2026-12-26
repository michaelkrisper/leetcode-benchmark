// @algo Ticks off existing numbers in a bit set (12 KB, fits into the L1 cache) instead of moving them around; the first free bit is the answer
using System.Numerics;

public class Solution
{
    public int FirstMissingPositive(ReadOnlySpan<int> nums)
    {
        Span<ulong> seen = stackalloc ulong[100000 / 64 + 2];
        seen.Clear();
        foreach (int num in nums)
        {
            uint x = Math.Min((uint)num - 1, (uint)nums.Length + 1); // too large, zero and negative: the bit after the possible answers
            seen[(int)(x >> 6)] |= 1UL << (int)x;
        }
        int w = seen.IndexOfAnyExcept(ulong.MaxValue);
        return w * 64 + BitOperations.TrailingZeroCount(~seen[w]) + 1;
    }
}
