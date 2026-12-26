// @algo Vectorized span search instead of a binary search: the first end that is not smaller than x, 16 comparisons at once
public class Solution
{
    public int LengthOfLIS(ReadOnlySpan<int> nums)
    {
        Span<short> tails = stackalloc short[nums.Length]; // tails[k]: smallest end of an increasing subsequence of length k + 1
        int size = 0;
        foreach (int num in nums)
        {
            short x = (short)num;
            int at = tails[..size].IndexOfAnyInRange(x, short.MaxValue);
            tails[at < 0 ? size++ : at] = x;
        }
        return size;
    }
}
