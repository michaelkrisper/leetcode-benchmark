// @algo Computes four rows at once: within a row every step has to wait for the previous one, four rows side by side keep the CPU busy
public class Solution
{
    public int MinPathSum(int[][] grid)
    {
        const int Inf = int.MaxValue / 2;
        Span<int> best = stackalloc int[grid[0].Length]; // cheapest path to each cell of the row above
        best.Fill(Inf);
        best[0] = 0;
        int r = 0;
        for (; r + 4 <= grid.Length; r += 4)
        {
            Span<int> r0 = grid[r].AsSpan(0, best.Length), r1 = grid[r + 1].AsSpan(0, best.Length);
            Span<int> r2 = grid[r + 2].AsSpan(0, best.Length), r3 = grid[r + 3].AsSpan(0, best.Length);
            int a = Inf, b = Inf, c = Inf, d = Inf;
            for (int i = 0; i < best.Length; i++)
            {
                a = Math.Min(a, best[i]) + r0[i];
                b = Math.Min(b, a) + r1[i];
                c = Math.Min(c, b) + r2[i];
                d = Math.Min(d, c) + r3[i];
                best[i] = d;
            }
        }
        for (; r < grid.Length; r++)
        {
            int[] row = grid[r];
            int a = Inf;
            for (int i = 0; i < best.Length; i++) best[i] = a = Math.Min(a, best[i]) + row[i];
        }
        return best[^1];
    }
}
