// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix = Solution.ToGrid($)
public class Solution
{
    public record Grid(int[] Cells, int Rows, int Cols);

    public int[] SpiralOrder(Grid m)
    {
        int[] cells = m.Cells, res = new int[cells.Length];
        Span<int> length = [m.Cols, m.Rows - 1], step = [1, m.Cols, -1, -m.Cols];
        int at = -1, n = 0;
        for (int turn = 0; length[turn & 1] > 0; turn++)
        {
            int k = length[turn & 1]--, d = step[turn & 3];
            foreach (ref int x in res.AsSpan(n, k)) x = cells[at += d];
            n += k;
        }
        return res;
    }

    public static Grid ToGrid(int[][] rows) => new(rows.SelectMany(r => r).ToArray(), rows.Length, rows[0].Length);
}
