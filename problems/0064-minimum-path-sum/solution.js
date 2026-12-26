/**
 * @param {number[][]} grid
 * @return {number}
 */
var minPathSum = function (grid) {
    const n = grid[0].length;
    const cost = new Array(n).fill(Infinity);
    cost[0] = 0;
    for (const row of grid) {
        cost[0] += row[0];
        for (let j = 1; j < n; j++) cost[j] = Math.min(cost[j], cost[j - 1]) + row[j];
    }
    return cost[n - 1];
};
