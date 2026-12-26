public class Solution
{
    public IList<IList<string>> SolveNQueens(int n)
    {
        var res = new List<IList<string>>();
        Place(0, 0, 0, 0, new int[n], res);
        return res;
    }

    private static void Place(int row, int cols, int diag, int anti, int[] queens, List<IList<string>> res)
    {
        int n = queens.Length;
        if (row == n)
        {
            var board = new string[n];
            for (int r = 0; r < n; r++)
            {
                var line = new char[n];
                Array.Fill(line, '.');
                line[queens[r]] = 'Q';
                board[r] = new string(line);
            }
            res.Add(board);
            return;
        }
        int taken = cols | diag | anti;  // columns attacked in this row
        for (int c = 0; c < n; c++)
        {
            int bit = 1 << c;
            if ((taken & bit) != 0) continue;
            queens[row] = c;
            Place(row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1, queens, res);
        }
    }
}
