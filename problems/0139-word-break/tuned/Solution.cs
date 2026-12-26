// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length
using System.Numerics;
using System.Runtime.InteropServices;

public class Solution
{
    /// <summary>Hash of the first and last four letters and the length.</summary>
    static int SlotOf(ReadOnlySpan<char> w)
    {
        if (w.Length < 4) return w[0] + w[w.Length / 2] * 29 + w[^1] * 379 & 2047;
        ulong first = MemoryMarshal.Read<ulong>(MemoryMarshal.AsBytes(w)), last = MemoryMarshal.Read<ulong>(MemoryMarshal.AsBytes(w[^4..]));
        return (int)((first * 0x9E3779B97F4A7C15 ^ last + (ulong)w.Length) * 0xD6E8FEB86659FD93 >> 53);
    }

    public bool WordBreak(string text, IList<string> wordDict)
    {
        ReadOnlySpan<char> s = text;
        Span<short> heads = stackalloc short[2048], next = stackalloc short[wordDict.Count]; // words with the same hash
        heads.Fill(-1);
        uint lens = 0, behind = 1; // bit k: a word has length k; s can be split up to k letters before the current end
        for (int w = 0; w < next.Length; w++)
        {
            string word = wordDict[w];
            ref short head = ref heads[SlotOf(word)];
            next[w] = head;
            head = (short)w;
            lens |= 1u << word.Length;
        }
        for (int end = 1; end <= s.Length; end++)
        {
            behind <<= 1;
            for (uint open = lens & behind; open != 0; open &= open - 1)
            {
                int len = BitOperations.TrailingZeroCount(open);
                var part = s.Slice(end - len, len);
                int w = heads[SlotOf(part)];
                while (w >= 0 && !part.SequenceEqual(wordDict[w])) w = next[w];
                if (w >= 0)
                {
                    behind |= 1;
                    break;
                }
            }
        }
        return (behind & 1) != 0;
    }
}
