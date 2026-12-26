// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
// @in grid Uint8Array[] = toBytes($)
const WORDS = 10; // 300 columns
const parent = new Uint16Array(300 * 150);
// cells with land, leftmost cell of each strip, number of the last strip before the word
const land = new Int32Array(WORDS), first = new Int32Array(WORDS), id = new Int32Array(WORDS);

function find(x: number): number {
    while (parent[x] !== x) x = parent[x] = parent[parent[x]];
    return x;
}

function bitCount(x: number): number {
    x -= x >>> 1 & 0x55555555;
    x = (x & 0x33333333) + (x >>> 2 & 0x33333333);
    return Math.imul(x + (x >>> 4) & 0x0f0f0f0f, 0x01010101) >>> 24;
}

function numIslands(grid: Uint8Array[]): number {
    const n = grid[0].length, words = (n + 31) >> 5;
    let strips = 0, joined = 0;
    land.fill(0);
    for (const cells of grid) {
        let carry = 0, carryTouch = 0;
        for (let w = 0; w < words; w++) {
            let bits = 0;
            for (let c = Math.min(32 * w + 32, n) - 1; c >= 32 * w; c--) bits = bits << 1 | cells[c];
            const rowFirst = bits & ~(bits << 1 | carry), rowId = strips - 1;
            carry = bits >>> 31;
            for (const end = strips + bitCount(rowFirst); strips < end; strips++) parent[strips] = strips;
            const common = bits & land[w];
            let touch = common & ~(common << 1 | carryTouch);
            carryTouch = common >>> 31;
            for (; touch !== 0; touch &= touch - 1) {
                const upTo = touch ^ (touch - 1);
                const x = find(rowId + bitCount(rowFirst & upTo)), y = find(id[w] + bitCount(first[w] & upTo));
                if (x !== y) joined++;
                if (x > y) parent[x] = y;
                else parent[y] = x;
            }
            land[w] = bits;
            first[w] = rowFirst;
            id[w] = rowId;
        }
    }
    return strips - joined;
}

function toBytes(grid: string[][]): Uint8Array[] {
    return grid.map((row) => Uint8Array.from(row, Number));
}
