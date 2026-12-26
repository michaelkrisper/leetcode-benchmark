/**
 * @param {number} n
 * @return {string[][]}
 */
var solveNQueens = function (n) {
    const res = [];
    const queens = new Array(n).fill(0);
    const place = (row, cols, diag, anti) => {
        if (row === n) {
            res.push(queens.map((c) => ".".repeat(c) + "Q" + ".".repeat(n - 1 - c)));
            return;
        }
        const taken = cols | diag | anti; // columns attacked in this row
        for (let c = 0; c < n; c++) {
            const bit = 1 << c;
            if (taken & bit) continue;
            queens[row] = c;
            place(row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1);
        }
    };
    place(0, 0, 0, 0);
    return res;
};
