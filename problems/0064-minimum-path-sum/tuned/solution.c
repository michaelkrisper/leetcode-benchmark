// @algo Computes four rows at once: within a row every step has to wait for the previous one, four rows side by side keep the CPU busy; the grid is one array
// @in grid Grid = toGrid($)
typedef struct {
    int* cells;  // rows one after the other
    int m, n;
} Grid;

static Grid toGrid(int** rows, int m, int* cols) {
    Grid g = {malloc(m * *cols * sizeof(int)), m, *cols};
    for (int r = 0; r < m; r++) memcpy(g.cells + r * g.n, rows[r], g.n * sizeof(int));
    return g;
}

static inline int min(int a, int b) {
    return a < b ? a : b;
}

int minPathSum(Grid grid) {
    int m = grid.m, n = grid.n, best[200] = {0};  // cheapest path to each cell of the row above
    for (int c = 1; c < n; c++) best[c] = INT_MAX / 2;
    int r = 0;
    for (; r + 4 <= m; r += 4) {
        const int* cell = grid.cells + r * n;
        int a = INT_MAX / 2, b = a, c = a, d = a;
        for (int i = 0; i < n; i++, cell++) {
            a = min(a, best[i]) + cell[0];
            b = min(b, a) + cell[n];
            c = min(c, b) + cell[2 * n];
            d = min(d, c) + cell[3 * n];
            best[i] = d;
        }
    }
    for (; r < m; r++) {
        for (int i = 0, a = INT_MAX / 2; i < n; i++) best[i] = a = min(a, best[i]) + grid.cells[r * n + i];
    }
    return best[n - 1];
}
