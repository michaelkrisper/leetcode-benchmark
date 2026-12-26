// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
// @in nums Int32Array = Int32Array.from($)
let from = new Int32Array(100000), to = new Int32Array(100000); // kept between calls
const at = new Int32Array(2049);

function longestConsecutive(nums: Int32Array): number {
    const n = nums.length;
    if (n === 0) return 0;
    for (let i = 0; i < n; i++) from[i] = nums[i] ^ 0x80000000; // negative numbers first
    for (let shift = 0; shift < 32; shift += 11) {
        sortBy(from, to, n, shift);
        [from, to] = [to, from];
    }
    return longestRun(from, n);
}

function sortBy(from: Int32Array, to: Int32Array, n: number, shift: number) {
    at.fill(0);
    for (let i = 0; i < n; i++) at[(from[i] >>> shift & 2047) + 1]++;
    for (let v = 1; v < 2048; v++) at[v] += at[v - 1];
    for (let i = 0; i < n; i++) to[at[from[i] >>> shift & 2047]++] = from[i];
}

function longestRun(sorted: Int32Array, n: number): number {
    let run = 1, best = 1;
    for (let i = 1; i < n; i++) {
        const diff = (sorted[i] - sorted[i - 1]) | 0;
        run = diff === 1 ? run + 1 : diff === 0 ? run : 1;
        if (run > best) best = run;
    }
    return best;
}
