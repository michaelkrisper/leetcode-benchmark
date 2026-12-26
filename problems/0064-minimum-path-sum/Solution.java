class Solution {
    public int minPathSum(int[][] grid) {
        int n = grid[0].length;
        var cost = new int[n];
        Arrays.fill(cost, Integer.MAX_VALUE);
        cost[0] = 0;
        for (var row : grid) {
            cost[0] += row[0];
            for (int j = 1; j < n; j++) cost[j] = Math.min(cost[j], cost[j - 1]) + row[j];
        }
        return cost[n - 1];
    }
}
