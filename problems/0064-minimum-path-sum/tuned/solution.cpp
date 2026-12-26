// @algo Computes four rows at once: within a row every step has to wait for the previous one, four rows side by side keep the CPU busy; the grid is one array
// @in grid = toGrid($)
struct Grid {
    vector<int> cells;  // rows one after the other
    int m, n;
};

Grid toGrid(const vector<vector<int>>& rows) {
    Grid g{{}, (int)rows.size(), (int)rows[0].size()};
    for (const auto& row : rows) g.cells.insert(g.cells.end(), row.begin(), row.end());
    return g;
}

class Solution {
public:
    int minPathSum(const Grid& grid) {
        int m = grid.m, n = grid.n, r = 0;
        array<int, 200> best;  // cheapest path to each cell of the row above
        best.fill(INT_MAX / 2);
        best[0] = 0;
        for (; r + 4 <= m; r += 4) {
            const int* cell = &grid.cells[r * n];
            int a = INT_MAX / 2, b = a, c = a, d = a;
            for (int i = 0; i < n; ++i, ++cell) {
                a = min(a, best[i]) + cell[0];
                b = min(b, a) + cell[n];
                c = min(c, b) + cell[2 * n];
                d = min(d, c) + cell[3 * n];
                best[i] = d;
            }
        }
        for (; r < m; ++r) {
            for (int i = 0, a = INT_MAX / 2; i < n; ++i) best[i] = a = min(a, best[i]) + grid.cells[r * n + i];
        }
        return best[n - 1];
    }
};
