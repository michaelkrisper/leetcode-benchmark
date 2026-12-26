// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out = toLists($)
type Boards = { text: Uint8Array; n: number }; // all boards one after the other, n rows of n characters each

const found = new Int8Array(352 * 9), path = new Int8Array(9); // column of the queen in every row
let end = 0;

function solveNQueens(n: number): Boards {
    end = 0;
    for (let c = 0; c < n >> 1; c++) {
        path[0] = c;
        place(n, 1, 1 << c, 2 << c, 1 << c >> 1);
    }
    const mirrored = end;
    if (n % 2 === 1) {
        const c = path[0] = n >> 1;
        place(n, 1, 1 << c, 2 << c, 1 << c >> 1);
    }
    const text = new Uint8Array((end + mirrored) * n).fill(46);
    let at = 0;
    for (let i = 0; i < end; i++, at += n) text[at + found[i]] = 81;
    for (let i = 0; i < mirrored; i++, at += n) text[at + n - 1 - found[i]] = 81;
    return { text, n };
}

function place(n: number, row: number, cols: number, left: number, right: number): void {
    if (row === n) {
        for (let r = 0; r < n; r++) found[end + r] = path[r];
        end += n;
        return;
    }
    for (let free = (1 << n) - 1 & ~(cols | left | right); free !== 0; free &= free - 1) {
        const bit = free & -free;
        path[row] = 31 - Math.clz32(bit);
        place(n, row + 1, cols | bit, (left | bit) << 1, (right | bit) >> 1);
    }
}

function toLists(b: Boards): string[][] {
    const { text, n } = b;
    return Array.from({ length: text.length / (n * n) }, (_, i) =>
        Array.from({ length: n }, (_, r) => String.fromCharCode(...text.subarray((i * n + r) * n, (i * n + r + 1) * n))));
}
