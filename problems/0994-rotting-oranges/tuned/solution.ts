// @algo The grid as one bit mask per row: a minute is a few bit operations per row instead of a queue
const fresh = new Int32Array(12), rotten = new Int32Array(12); // one bit mask per row, with an empty row before and after

function orangesRotting(grid: number[][]): number {
    const m = grid.length;
    let left;
    for (let r = 0; r < m; r++) {
        const row = grid[r];
        let f = 0, x = 0;
        for (let c = 0; c < row.length; c++) {
            f |= (row[c] & 1) << c;
            x |= (row[c] >> 1) << c;
        }
        fresh[r + 1] = f;
        rotten[r + 1] = x;
    }
    rotten[m + 1] = 0;
    for (let minutes = 0; ; minutes++) {
        let above = 0, now = rotten[1], any = 0;
        left = 0;
        for (let r = 1; r <= m; r++) {
            const below = rotten[r + 1], next = (now << 1 | now >> 1 | above | below) & fresh[r];
            rotten[r] = next;
            fresh[r] ^= next;
            any |= next;
            left |= fresh[r];
            above = now;
            now = below;
        }
        if (any === 0) return left === 0 ? minutes : -1;
    }
}
