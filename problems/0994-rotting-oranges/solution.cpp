class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        static constexpr int DIRS[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int m = grid.size(), n = grid[0].size();
        vector<pair<int, int>> rotten;
        int fresh = 0;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 2) rotten.emplace_back(r, c);
                else if (grid[r][c] == 1) ++fresh;
            }
        }
        int minutes = 0;
        while (!rotten.empty() && fresh > 0) {
            ++minutes;
            vector<pair<int, int>> spread;
            for (auto [r, c] : rotten) {
                for (auto [dr, dc] : DIRS) {
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
                        grid[nr][nc] = 2;
                        --fresh;
                        spread.emplace_back(nr, nc);
                    }
                }
            }
            rotten = std::move(spread);
        }
        return fresh ? -1 : minutes;
    }
};
