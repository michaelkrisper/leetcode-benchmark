// @algo All reachable sums as a bit set: "+ x" is a shift by x bits, one machine word handles 64 sums at once
function canPartition(nums: number[]): boolean {
    let total = 0;
    for (const x of nums) total += x;
    if (total % 2 !== 0) return false;
    const half = total / 2, words = (half >> 5) + 1;
    const sums = new Int32Array(words + 4); // bit s + 128: s is a sum of a subset
    sums[4] = 1;
    for (const x of nums) {
        const skip = x >> 5, shift = x & 31, rest = 31 - shift;
        for (let w = words + 3, from = w - skip; w >= 4; w--, from--) {
            sums[w] |= sums[from] << shift | sums[from - 1] >>> 1 >>> rest;
        }
    }
    return (sums[4 + (half >> 5)] >> (half & 31) & 1) === 1;
}
