// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @out = $.ToLists()
using System.Numerics;

/// <summary>Eight sbyte each, the first Len count.</summary>
public record Rows(ulong[] Items, int Len)
{
    public int[][] ToLists() => Items.Select(row => Enumerable.Range(0, Len).Select(k => (int)(sbyte)(row >> 8 * k)).ToArray()).ToArray();
}

public class Solution
{
    public Rows Permute(ReadOnlySpan<int> nums)
    {
        int total = 1, size = 1;
        for (int k = 2; k <= nums.Length; k++) total *= k;
        var rows = new ulong[total];
        for (int k = 0; k < nums.Length; k++)
        {
            for (int at = k; at >= 0; at--) Insert(rows.AsSpan(0, size), nums[k], at, rows.AsSpan(at * size, size));
            size *= k + 1;
        }
        return new(rows, nums.Length);
    }

    static void Insert(ReadOnlySpan<ulong> rows, int num, int at, Span<ulong> to)
    {
        ulong before = (1UL << 8 * at) - 1, x = (ulong)(byte)num << 8 * at;
        var before4 = new Vector<ulong>(before);
        var x4 = new Vector<ulong>(x);
        int i = 0;
        for (; i <= rows.Length - Vector<ulong>.Count; i += Vector<ulong>.Count)
        {
            var row = new Vector<ulong>(rows[i..]);
            (row & before4 | Vector.AndNot(row, before4) << 8 | x4).CopyTo(to[i..]);
        }
        for (; i < rows.Length; i++) to[i] = rows[i] & before | (rows[i] & ~before) << 8 | x;
    }
}
