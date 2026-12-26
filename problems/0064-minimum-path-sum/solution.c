int minPathSum(int** grid, int gridSize, int* gridColSize) {
    int n = gridColSize[0];
    int cost[n];
    cost[0] = 0;
    for (int j = 1; j < n; j++) cost[j] = INT_MAX;
    for (int i = 0; i < gridSize; i++) {
        cost[0] += grid[i][0];
        for (int j = 1; j < n; j++) {
            cost[j] = (cost[j] < cost[j - 1] ? cost[j] : cost[j - 1]) + grid[i][j];
        }
    }
    return cost[n - 1];
}
