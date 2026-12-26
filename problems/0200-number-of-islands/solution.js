/**
 * @param {character[][]} grid
 * @return {number}
 */
var numIslands = function (grid) {
    const rows = grid.length, cols = grid[0].length;
    const DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    let count = 0;
    const stack = [];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== "1") continue;
            // sink the whole island
            count++;
            grid[r][c] = "0";
            stack.push([r, c]);
            while (stack.length > 0) {
                const [y, x] = stack.pop();
                for (const [dy, dx] of DIRS) {
                    const ny = y + dy, nx = x + dx;
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === "1") {
                        grid[ny][nx] = "0";
                        stack.push([ny, nx]);
                    }
                }
            }
        }
    }
    return count;
};
