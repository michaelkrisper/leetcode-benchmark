// @algo Binomial coefficient instead of a table: number of paths = (m+n-2 choose m-1), a few multiplications and divisions
function uniquePaths(m: number, n: number): number {
    const down = Math.min(m, n) - 1, right = Math.max(m, n) - 1;
    let paths = 1;
    for (let i = 1; i <= down; i++) paths = paths * (right + i) / i;
    return paths;
}
