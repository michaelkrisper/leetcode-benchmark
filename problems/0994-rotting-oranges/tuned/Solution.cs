// @algo The whole grid as a bit mask (11 bits per row): a minute is four shifts instead of a queue
public class Solution
{
    public int OrangesRotting(int[][] grid)
    {
        // rows 0-4 and 5-9, 11 bits per row, the last one stays empty
        ulong fresh1 = 0, fresh2 = 0, a = 0, b = 0;
        for (int r = 0; r < grid.Length; r++)
        {
            int[] row = grid[r];
            int f = 0, x = 0, shift = 11 * (r % 5);
            for (int c = 0; c < row.Length; c++)
            {
                f |= (row[c] & 1) << c;
                x |= (row[c] >> 1) << c;
            }
            if (r < 5) (fresh1, a) = (fresh1 | (ulong)f << shift, a | (ulong)x << shift);
            else (fresh2, b) = (fresh2 | (ulong)f << shift, b | (ulong)x << shift);
        }
        for (int minutes = 0; ; minutes++)
        {
            (a, b) = ((a << 1 | a >> 1 | a << 11 | a >> 11 | b << 44) & fresh1, (b << 1 | b >> 1 | b << 11 | b >> 11 | a >> 44) & fresh2);
            if ((a | b) == 0) return (fresh1 | fresh2) == 0 ? minutes : -1;
            fresh1 ^= a;
            fresh2 ^= b;
        }
    }
}
