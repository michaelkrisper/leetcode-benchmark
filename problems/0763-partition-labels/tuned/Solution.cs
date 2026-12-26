// @algo First and last position of each letter in one pass without jumps, then only the at most 26 letters are merged instead of looking at every character again
using System.Numerics;

public class Solution
{
    public int[] PartitionLabels(string s)
    {
        Span<int> first = stackalloc int[32], last = stackalloc int[32], res = stackalloc int[26]; // first: position + 1, 0 = no such letter
        Span<ulong> starts = stackalloc ulong[8]; // bit i: a letter occurs for the first time at i
        first.Clear();
        starts.Clear();
        for (int i = 0; i < s.Length; i++) last[s[i] & 31] = i;
        for (int i = s.Length - 1; i >= 0; i--) first[s[i] & 31] = i + 1;
        foreach (int f in first)
        {
            if (f > 0) starts[f - 1 >> 6] |= 1UL << f - 1;
        }
        int size = 0, from = 0, end = 0;
        for (int w = 0; w < 8; w++)
        {
            for (ulong m = starts[w]; m != 0; m &= m - 1)
            {
                int i = w * 64 + BitOperations.TrailingZeroCount(m);
                if (i > end)
                {
                    res[size++] = i - from;
                    from = i;
                }
                end = Math.Max(end, last[s[i] & 31]);
            }
        }
        res[size++] = s.Length - from;
        return res[..size].ToArray();
    }
}
