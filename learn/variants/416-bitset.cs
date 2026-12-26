public class Solution
{
    public bool CanPartition(int[] nums)
    {
        int total = 0;
        foreach (int x in nums) total += x;
        if (total % 2 != 0) return false;
        int half = total / 2;
        var possible = new ulong[half / 64 + 1];  // bit s: s is a sum of a subset
        possible[0] = 1;
        foreach (int x in nums)
        {
            int skip = x / 64, shift = x % 64;
            for (int w = possible.Length - 1; w >= skip; w--)
            {
                ulong moved = possible[w - skip] << shift;
                if (shift > 0 && w > skip) moved |= possible[w - skip - 1] >> (64 - shift);
                possible[w] |= moved;
            }
        }
        return (possible[half / 64] >> half % 64 & 1) == 1;
    }
}
