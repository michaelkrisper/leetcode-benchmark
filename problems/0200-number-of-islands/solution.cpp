class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        static constexpr pair<int, int> DIRS[] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int rows = grid.size(), cols = grid[0].size();
        int count = 0;
        vector<pair<int, int>> stack;
        for (int r = 0; r < rows; ++r) {
            for (int c = 0; c < cols; ++c) {
                if (grid[r][c] != '1') continue;
                // sink the whole island
                ++count;
                grid[r][c] = '0';
                stack.emplace_back(r, c);
                while (!stack.empty()) {
                    auto [y, x] = stack.back();
                    stack.pop_back();
                    for (auto [dy, dx] : DIRS) {
                        int ny = y + dy, nx = x + dx;
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == '1') {
                            grid[ny][nx] = '0';
                            stack.emplace_back(ny, nx);
                        }
                    }
                }
            }
        }
        return count;
    }
};
