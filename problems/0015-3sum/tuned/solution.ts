// @algo Remembers existing values in a byte array: one lookup per pair (a, b) instead of two pointers with unpredictable jumps; triplets one after the other in one array
// @in nums Int32Array = Int32Array.from($)
// @out = toLists($)
const LIM = 100000;
const counts = new Uint8Array(2 * LIM + 1); // of each value, at most 3
let found = new Int32Array(3 << 12), end = 0;

/** Three numbers per triplet. */
function threeSum(nums: Int32Array): Int32Array {
    const vals = new Int32Array(nums.length); // distinct, sorted
    let n = 0;
    for (const v of nums) {
        if (counts[v + LIM] === 0) vals[n++] = v;
        if (counts[v + LIM] < 3) counts[v + LIM]++;
    }
    vals.subarray(0, n).sort();
    end = 0;
    if (counts[LIM] === 3) add(0, 0, 0);
    let middle = n - 1;
    for (let i = 0; i < n && vals[i] < 0; i++) {
        const a = vals[i], half = -a / 2, least = Math.max(a, -a - vals[n - 1] - 1);
        if (counts[a + LIM] > 1 && -2 * a <= LIM && counts[LIM - 2 * a] > 0) add(a, a, -2 * a);
        if (a % 2 === 0 && counts[LIM + half] > 1) add(a, half, half);
        while (vals[middle] >= half) middle--;
        // a < b < c = -a - b: b runs down from the middle as long as c is not too large
        for (let j = middle; vals[j] > least; j--) {
            const b = vals[j];
            if (counts[LIM - a - b] !== 0) add(a, b, -a - b);
        }
    }
    for (const v of nums) counts[v + LIM] = 0;
    return found.slice(0, end);
}

function add(a: number, b: number, c: number): void {
    if (end === found.length) {
        const larger = new Int32Array(2 * end);
        larger.set(found);
        found = larger;
    }
    found[end] = a;
    found[end + 1] = b;
    found[end + 2] = c;
    end += 3;
}

function toLists(triplets: Int32Array): number[][] {
    return Array.from({ length: triplets.length / 3 }, (_, i) => Array.from(triplets.subarray(3 * i, 3 * i + 3)));
}
