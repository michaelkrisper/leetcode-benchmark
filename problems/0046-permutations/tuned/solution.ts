// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @out = toLists($)
type Rows = { rows: Int32Array; len: number }; // eight int8 per row (2 numbers), the first len count

function permute(nums: number[]): Rows {
    const len = nums.length;
    let total = 1, size = 1;
    for (let k = 2; k <= len; k++) total *= k;
    const rows = new Int32Array(2 * total);
    for (let k = 0; k < len; k++) {
        for (let at = k; at >= 0; at--) insert(rows, size, nums[k], at);
        size *= k + 1;
    }
    return { rows, len };
}

function insert(rows: Int32Array, size: number, num: number, at: number): void {
    const before = (1 << 8 * (at & 3)) - 1, x = (num & 255) << 8 * (at & 3);
    for (let from = 0, to = 2 * at * size; from < 2 * size; from += 2, to += 2) {
        const low = rows[from], high = rows[from + 1];
        if (at < 4) {
            rows[to] = low & before | (low & ~before) << 8 | x;
            rows[to + 1] = high << 8 | low >>> 24;
        } else {
            rows[to] = low;
            rows[to + 1] = high & before | (high & ~before) << 8 | x;
        }
    }
}

function toLists(r: Rows): number[][] {
    const bytes = new Int8Array(r.rows.buffer);
    return Array.from({ length: bytes.length / 8 }, (_, i) => Array.from(bytes.subarray(8 * i, 8 * i + r.len)));
}
