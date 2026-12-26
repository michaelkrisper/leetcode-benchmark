// @algo All reachable sums as a bit set: "+ x" is a shift by x bits, one machine word handles 64 sums at once
using System.Runtime.Intrinsics;

public class Solution
{
    public bool CanPartition(ReadOnlySpan<int> nums)
    {
        int total = 0;
        foreach (int x in nums) total += x;
        if (total % 2 == 1) return false;
        int half = total / 2;
        Span<ulong> sums = stackalloc ulong[166], next = stackalloc ulong[166]; // bit s + 128: s is a sum of a subset
        sums.Clear();
        sums[2] = 1;
        foreach (int x in nums)
        {
            next[0] = next[1] = 0;
            ref ulong from = ref sums[2 - x / 64], lower = ref sums[1 - x / 64];
            int shift = x % 64;
            for (nuint w = 0; w <= (nuint)half / 64; w += 4)
            {
                var moved = Vector256.LoadUnsafe(ref from, w) << shift | Vector256.LoadUnsafe(ref lower, w) >>> 1 >>> 63 - shift;
                (Vector256.LoadUnsafe(ref sums[2], w) | moved).StoreUnsafe(ref next[2], w);
            }
            var t = sums;
            sums = next;
            next = t;
        }
        return (sums[2 + half / 64] >> half % 64 & 1) == 1;
    }
}
