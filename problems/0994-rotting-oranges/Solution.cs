public class Solution
{
    private static readonly (int, int)[] Dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)];

    public int OrangesRotting(int[][] grid)
    {
        int m = grid.Length, n = grid[0].Length;
        var rotten = new List<(int, int)>();
        int fresh = 0;
        for (int r = 0; r < m; r++)
        {
            for (int c = 0; c < n; c++)
            {
                if (grid[r][c] == 2) rotten.Add((r, c));
                else if (grid[r][c] == 1) fresh++;
            }
        }
        int minutes = 0;
        while (rotten.Count > 0 && fresh > 0)
        {
            minutes++;
            var spread = new List<(int, int)>();
            foreach (var (r, c) in rotten)
            {
                foreach (var (dr, dc) in Dirs)
                {
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1)
                    {
                        grid[nr][nc] = 2;
                        fresh--;
                        spread.Add((nr, nc));
                    }
                }
            }
            rotten = spread;
        }
        return fresh > 0 ? -1 : minutes;
    }
}
