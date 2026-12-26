/**
 * @param {number[]} nums
 * @return {boolean}
 */
var canPartition = function (nums) {
    let total = 0;
    for (const x of nums) total += x;
    if (total % 2 !== 0) return false;
    const half = total / 2;
    const possible = new Array(half + 1).fill(false); // sums of subsets of the numbers so far
    possible[0] = true;
    for (const x of nums) {
        for (let s = half; s >= x; s--) {
            if (possible[s - x]) possible[s] = true;
        }
    }
    return possible[half];
};
