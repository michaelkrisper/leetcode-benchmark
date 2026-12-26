// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
// @in nums Int32Array = Int32Array.from($)
// @out = Array.from($)
const LIMIT = 10000, STEP = 512;
const freq = new Int32Array(2 * LIMIT + 1), classes = new Int32Array(196), exact = new Int32Array(STEP);

function topKFrequent(nums: Int32Array, k: number): Int32Array {
    freq.fill(0);
    classes.fill(0);
    exact.fill(0);
    for (let i = 0; i < nums.length; i++) freq[nums[i] + LIMIT]++;
    // k-th largest frequency: first its class, then the exact value
    for (let v = 0; v < freq.length; v++) classes[freq[v] >> 9]++;
    let c = classes.length - 1, f = STEP - 1, rest = k;
    while (classes[c] < rest) rest -= classes[c--];
    for (let v = 0; v < freq.length; v++) {
        const offset = freq[v] - c * STEP;
        if (offset >= 0 && offset < STEP) exact[offset]++;
    }
    while (exact[f] < rest) rest -= exact[f--];
    const least = c * STEP + f, res = new Int32Array(k);
    for (let v = 0, n = 0; v < freq.length; v++) {
        if (freq[v] >= least) res[n++] = v - LIMIT;
    }
    return res;
}
