const DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]];

/**
 * @param {number[][]} grid
 * @return {number}
 */
var orangesRotting = function (grid) {
    const m = grid.length, n = grid[0].length;
    let rotten = [];
    let fresh = 0;
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if (grid[r][c] === 2) rotten.push([r, c]);
            else if (grid[r][c] === 1) fresh++;
        }
    }
    let minutes = 0;
    while (rotten.length > 0 && fresh > 0) {
        minutes++;
        const spread = [];
        for (const [r, c] of rotten) {
            for (const [dr, dc] of DIRS) {
                const nr = r + dr, nc = c + dc;
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] === 1) {
                    grid[nr][nc] = 2;
                    fresh--;
                    spread.push([nr, nc]);
                }
            }
        }
        rotten = spread;
    }
    return fresh > 0 ? -1 : minutes;
};
