// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out = $.ToLists()
using System.Numerics;

/// <summary>Lengths of the pieces, one byte each: 16 per partition.</summary>
public record Partitions(string S, (ulong Low, ulong High)[] Rows)
{
    public List<List<string>> ToLists() => Rows.Select(row =>
    {
        var pieces = new List<string>();
        for (int at = 0, k = 0; at < S.Length; k++)
        {
            int len = (int)((k < 8 ? row.Low >> 8 * k : row.High >> 8 * (k - 8)) & 255);
            pieces.Add(S.Substring(at, len));
            at += len;
        }
        return pieces;
    }).ToList();
}

public class Solution
{
    static readonly (ulong Low, ulong High)[] rows = new (ulong, ulong)[1 << 15]; // partitions of all suffixes except the whole string

    public Partitions Partition(string s)
    {
        int n = s.Length, total = 1;
        Span<int> first = stackalloc int[17], count = stackalloc int[17];
        Span<uint> ends = stackalloc uint[17]; // ends[i] bit e: s[i..e) is a palindrome
        ends.Clear();
        for (int center = 0; center < 2 * n; center++)
        {
            for (int l = center / 2, r = (center + 1) / 2; l >= 0 && r < n && s[l] == s[r]; l--, r++) ends[l] |= 2u << r;
        }
        rows[0] = default;
        first[n] = 0;
        count[n] = 1;
        (ulong Low, ulong High)[] res = null;
        for (int i = n - 1; i >= 0; i--)
        {
            count[i] = 0;
            for (uint m = ends[i]; m != 0; m &= m - 1) count[i] += count[BitOperations.TrailingZeroCount(m)];
            if (i == 0) res = new (ulong, ulong)[count[0]];
            var to = i == 0 ? res : rows.AsSpan(total, count[i]);
            first[i] = total;
            total += count[i];
            for (uint m = ends[i]; m != 0; m &= m - 1)
            {
                int e = BitOperations.TrailingZeroCount(m);
                Prepend((ulong)(e - i), rows.AsSpan(first[e], count[e]), to);
                to = to[count[e]..];
            }
        }
        return new(s, res);
    }

    static void Prepend(ulong piece, ReadOnlySpan<(ulong Low, ulong High)> from, Span<(ulong, ulong)> to)
    {
        to = to[..from.Length];
        for (int k = 0; k < from.Length; k++) to[k] = (from[k].Low << 8 | piece, from[k].High << 8 | from[k].Low >> 56);
    }
}
