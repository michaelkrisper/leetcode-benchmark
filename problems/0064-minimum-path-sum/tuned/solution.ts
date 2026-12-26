// @algo Computes four rows at once: within a row every step has to wait for the previous one, four rows side by side keep the CPU busy
function minPathSum(grid: number[][]): number {
    const m = grid.length, n = grid[0].length, inf = 1 << 29;
    const best = new Int32Array(n).fill(inf); // cheapest path to each cell of the row above
    best[0] = 0;
    let r = 0;
    for (; r + 4 <= m; r += 4) {
        const r0 = grid[r], r1 = grid[r + 1], r2 = grid[r + 2], r3 = grid[r + 3];
        let a = inf, b = inf, c = inf, d = inf;
        for (let i = 0; i < n; i++) {
            a = Math.min(a, best[i]) + r0[i];
            b = Math.min(b, a) + r1[i];
            c = Math.min(c, b) + r2[i];
            d = Math.min(d, c) + r3[i];
            best[i] = d;
        }
    }
    for (; r < m; r++) {
        const row = grid[r];
        for (let i = 0, a = inf; i < n; i++) best[i] = a = Math.min(a, best[i]) + row[i];
    }
    return best[n - 1];
}
