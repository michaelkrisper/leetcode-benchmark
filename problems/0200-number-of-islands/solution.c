int numIslands(char** grid, int gridSize, int* gridColSize) {
    static const int DY[] = {1, -1, 0, 0}, DX[] = {0, 0, 1, -1};
    int rows = gridSize, cols = gridColSize[0];
    int count = 0;
    int* stack = malloc(rows * cols * sizeof(int));
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != '1') continue;
            // sink the whole island
            count++;
            grid[r][c] = '0';
            int top = 0;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top];
                int y = cell / cols, x = cell % cols;
                for (int d = 0; d < 4; d++) {
                    int ny = y + DY[d], nx = x + DX[d];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == '1') {
                        grid[ny][nx] = '0';
                        stack[top++] = ny * cols + nx;
                    }
                }
            }
        }
    }
    free(stack);
    return count;
}
