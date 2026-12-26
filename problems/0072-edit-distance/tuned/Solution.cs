// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 64 Zellen einer Spalte auf einmal
public class Solution
{
    public int MinDistance(string word1, string word2)
    {
        int m = word1.Length, words = (m + 63) / 64, top = (m - 1) & 63, dist = m;
        if (m == 0) return word2.Length;
        Span<ulong> match = stackalloc ulong[26 * words]; // positions of each letter in word1
        for (int i = 0; i < m; i++) match[(word1[i] - 'a') * words + i / 64] |= 1ul << (i & 63);
        Span<ulong> up = stackalloc ulong[words], down = stackalloc ulong[words]; // cells one more or one less than the cell above
        up.Fill(ulong.MaxValue);
        foreach (char c in word2)
        {
            var eq = match.Slice((c - 'a') * words, words);
            ulong right = 0, left = 0, more = 1, less = 0; // cells one more or less than their left neighbor
            for (int w = 0; w < eq.Length; w++)
            {
                ulong u = up[w], d = down[w], diag = eq[w] | d, e = eq[w] | less;
                ulong same = (((e & u) + u) ^ u) | e;
                right = d | ~(same | u);
                left = u & same;
                ulong r = right << 1 | more, l = left << 1 | less;
                more = right >> 63;
                less = left >> 63;
                up[w] = l | ~(diag | r);
                down[w] = r & diag;
            }
            dist += (int)(right >> top & 1) - (int)(left >> top & 1);
        }
        return dist;
    }
}
