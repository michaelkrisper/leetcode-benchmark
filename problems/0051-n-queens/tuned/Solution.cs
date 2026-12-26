// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out = $.ToLists()
using System.Numerics;

/// <summary>All boards one after the other, N rows of N characters each.</summary>
public record Boards(byte[] Text, int N)
{
    public string[][] ToLists() => Text.Chunk(N).Select(r => System.Text.Encoding.ASCII.GetString(r)).Chunk(N).ToArray();
}

public class Solution
{
    static readonly ulong[] found = new ulong[352]; // 4 bits per row: column of the queen

    public Boards SolveNQueens(int n)
    {
        int count = 0;
        for (int c = 0; c < n / 2; c++) count = Place(count, n, 1, 1u << c, 2u << c, 1u << c >> 1, (ulong)c);
        int mirrored = count;
        if (n % 2 == 1) count = Place(count, n, 1, 1u << n / 2, 2u << n / 2, 1u << n / 2 >> 1, (ulong)n / 2);
        var all = new byte[(count + mirrored) * n * n];
        Array.Fill(all, (byte)'.');
        var text = all.AsSpan();
        for (int i = 0; i < count + mirrored; i++)
        {
            ulong board = found[i < count ? i : i - count];
            for (int r = 0; r < n; r++, board >>= 4, text = text[n..])
            {
                int col = (int)(board & 15);
                text[i < count ? col : n - 1 - col] = (byte)'Q';
            }
        }
        return new(all, n);
    }

    static int Place(int count, int n, int row, uint cols, uint left, uint right, ulong board)
    {
        if (row == n)
        {
            found[count] = board;
            return count + 1;
        }
        for (uint free = (1u << n) - 1 & ~(cols | left | right); free != 0; free &= free - 1)
        {
            uint bit = free & (uint)-(int)free;
            ulong queen = (ulong)BitOperations.TrailingZeroCount(bit) << 4 * row;
            count = Place(count, n, row + 1, cols | bit, (left | bit) << 1, (right | bit) >> 1, board | queen);
        }
        return count;
    }
}
