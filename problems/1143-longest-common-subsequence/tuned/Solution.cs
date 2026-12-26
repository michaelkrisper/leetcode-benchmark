// @algo Bit-parallel: one machine word computes 64 cells of a row at once with one addition including the carry
using System.Numerics;

public class Solution
{
    public int LongestCommonSubsequence(string text1, string text2)
    {
        int words = (text1.Length + 63) / 64;
        Span<ulong> match = stackalloc ulong[26 * words]; // positions of each letter in text1
        for (int i = 0; i < text1.Length; i++) match[(text1[i] - 'a') * words + i / 64] |= 1ul << (i & 63);
        Span<ulong> row = stackalloc ulong[words]; // bit i is 0 if the result grows with letter i of text1
        row.Fill(ulong.MaxValue);
        foreach (char c in text2)
        {
            var eq = match.Slice((c - 'a') * words, words);
            ulong carry = 0;
            for (int w = 0; w < eq.Length; w++)
            {
                ulong v = row[w], add = v & eq[w], sum = v + add + carry;
                carry = (v & add | (v | add) & ~sum) >> 63;
                row[w] = sum | (v & ~eq[w]);
            }
        }
        int res = 0;
        foreach (ulong v in row) res += BitOperations.PopCount(~v);
        return res;
    }
}
