public class Solution
{
    public int MinPathSum(int[][] grid)
    {
        int n = grid[0].Length;
        var cost = new int[n];
        Array.Fill(cost, int.MaxValue);
        cost[0] = 0;
        foreach (var row in grid)
        {
            cost[0] += row[0];
            for (int j = 1; j < n; j++) cost[j] = Math.Min(cost[j], cost[j - 1]) + row[j];
        }
        return cost[n - 1];
    }
}
