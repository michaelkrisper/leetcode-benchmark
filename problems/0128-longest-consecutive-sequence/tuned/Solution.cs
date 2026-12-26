// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
public class Solution
{
    static uint[] buf1 = new uint[100000], buf2 = new uint[100000]; // kept between calls

    public int LongestConsecutive(ReadOnlySpan<int> nums)
    {
        if (nums.IsEmpty) return 0;
        Span<uint> from = buf1.AsSpan(0, nums.Length), to = buf2.AsSpan(0, nums.Length);
        Span<int> counts = stackalloc int[3 * 2048];
        for (int i = 0; i < nums.Length; i++)
        {
            uint x = from[i] = (uint)nums[i] ^ 0x80000000; // negative numbers first
            counts[(int)(x & 2047)]++;
            counts[(int)(2048 + (x >> 11 & 2047))]++;
            counts[(int)(4096 + (x >> 22))]++;
        }
        for (int d = 0; d < 3; d++)
        {
            var at = counts.Slice(2048 * d, 2048);
            int sum = 0, shift = 11 * d;
            foreach (ref int c in at) (c, sum) = (sum, sum + c);
            foreach (uint x in from) to[at[(int)(x >> shift & 2047)]++] = x;
            var t = from;
            from = to;
            to = t;
        }
        uint run = 1, best = 1, last = from[0];
        foreach (uint x in from[1..])
        {
            uint diff = x - last;
            last = x;
            run = diff > 1 ? 1 : run + diff;
            best = Math.Max(best, run);
        }
        return (int)best;
    }
}
