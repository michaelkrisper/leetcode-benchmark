// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
// @in grid = $.Select(row => row.Select(c => (byte)c).ToArray()).ToArray()
using System.Numerics;
using System.Runtime.Intrinsics;

public class Solution
{
    /// <summary>64 cells of a row: land, leftmost cell of each strip, number of the last strip before.</summary>
    record struct Word(ulong Land, ulong First, int Id);

    static readonly ushort[] parent = new ushort[300 * 150];

    static int Find(int x)
    {
        var p = parent;
        while (p[x] != x) x = p[x] = p[p[x]];
        return x;
    }

    static ulong Starts(ulong bits, ref ulong carry)
    {
        ulong res = bits & ~(bits << 1 | carry);
        carry = bits >> 63;
        return res;
    }

    public int NumIslands(byte[][] grid)
    {
        Span<Word> above = stackalloc Word[5];
        Span<byte> cells = stackalloc byte[320];
        cells.Clear();
        int strips = 0, joined = 0;
        foreach (byte[] line in grid)
        {
            line.CopyTo(cells);
            ulong carry = 0, carryTouch = 0;
            for (int w = 0; w < above.Length; w++)
            {
                var bytes = cells.Slice(64 * w, 64); // lowest bit of '0' and '1'
                ulong low = Vector256.ShiftLeft(Vector256.Create<byte>(bytes), 7).ExtractMostSignificantBits();
                ulong land = low | (ulong)Vector256.ShiftLeft(Vector256.Create<byte>(bytes[32..]), 7).ExtractMostSignificantBits() << 32;
                var row = new Word(land, Starts(land, ref carry), strips - 1);
                for (int end = strips + BitOperations.PopCount(row.First); strips < end; strips++) parent[strips] = (ushort)strips;
                for (ulong touch = Starts(land & above[w].Land, ref carryTouch); touch != 0; touch &= touch - 1)
                {
                    ulong upTo = touch ^ (touch - 1);
                    int x = Find(row.Id + BitOperations.PopCount(row.First & upTo));
                    int y = Find(above[w].Id + BitOperations.PopCount(above[w].First & upTo));
                    if (x != y) joined++;
                    parent[Math.Max(x, y)] = (ushort)Math.Min(x, y);
                }
                above[w] = row;
            }
        }
        return strips - joined;
    }
}
