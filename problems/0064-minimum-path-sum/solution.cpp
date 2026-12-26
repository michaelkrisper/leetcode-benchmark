class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        int n = grid[0].size();
        vector<int> cost(n, INT_MAX);
        cost[0] = 0;
        for (const auto& row : grid) {
            cost[0] += row[0];
            for (int j = 1; j < n; ++j) cost[j] = min(cost[j], cost[j - 1]) + row[j];
        }
        return cost[n - 1];
    }
};
