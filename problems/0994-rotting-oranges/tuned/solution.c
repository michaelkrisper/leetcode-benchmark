// @algo The whole grid as a bit mask (11 bits per row): a minute is four shifts instead of a queue
typedef unsigned __int128 Cells;  // 11 bits per row, the last one stays empty

int orangesRotting(int** grid, int gridSize, int* gridColSize) {
    Cells fresh = 0, rotten = 0;
    for (int r = gridSize - 1; r >= 0; r--) {
        unsigned f = 0, x = 0;
        for (int c = 0; c < *gridColSize; c++) {
            f |= (grid[r][c] & 1) << c;
            x |= (grid[r][c] >> 1) << c;
        }
        fresh = fresh << 11 | f;
        rotten = rotten << 11 | x;
    }
    for (int minutes = 0;; minutes++) {
        rotten = (rotten << 1 | rotten >> 1 | rotten << 11 | rotten >> 11) & fresh;
        if (!rotten) return fresh ? -1 : minutes;
        fresh ^= rotten;
    }
}
