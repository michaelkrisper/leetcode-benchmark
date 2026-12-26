int orangesRotting(int** grid, int gridSize, int* gridColSize) {
    static const int DIRS[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    int m = gridSize, n = gridColSize[0];
    int queue[m * n];
    int head = 0, tail = 0, fresh = 0;
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            if (grid[r][c] == 2) queue[tail++] = r * n + c;
            else if (grid[r][c] == 1) fresh++;
        }
    }
    int minutes = 0;
    while (head < tail && fresh > 0) {
        minutes++;
        for (int end = tail; head < end; head++) {
            int r = queue[head] / n, c = queue[head] % n;
            for (int d = 0; d < 4; d++) {
                int nr = r + DIRS[d][0], nc = c + DIRS[d][1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
                    grid[nr][nc] = 2;
                    fresh--;
                    queue[tail++] = nr * n + nc;
                }
            }
        }
    }
    return fresh ? -1 : minutes;
}
