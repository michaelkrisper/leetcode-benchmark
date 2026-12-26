// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
public class Solution
{
    public int FindDuplicate(ReadOnlySpan<int> nums)
    {
        Span<ulong> seen = stackalloc ulong[100000 / 64 + 1];
        seen.Clear();
        foreach (int x in nums)
        {
            ulong bit = 1UL << x;
            ref ulong word = ref seen[x >> 6];
            if ((word & bit) != 0) return x;
            word |= bit;
        }
        return 0;
    }
}
