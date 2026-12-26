/**
 * @param {number[]} nums
 * @return {boolean}
 */
var canPartition = function (nums) {
    let total = 0;
    for (const x of nums) total += x;
    if (total % 2 !== 0) return false;
    const half = total / 2;
    const possible = new Int32Array((half >> 5) + 1); // bit s: s is a sum of a subset
    possible[0] = 1;
    for (const x of nums) {
        const skip = x >> 5, shift = x & 31;
        for (let w = possible.length - 1; w >= skip; w--) {
            let moved = possible[w - skip] << shift;
            if (shift > 0 && w > skip) moved |= possible[w - skip - 1] >>> (32 - shift);
            possible[w] |= moved;
        }
    }
    return (possible[half >> 5] >> (half & 31) & 1) === 1;
};
