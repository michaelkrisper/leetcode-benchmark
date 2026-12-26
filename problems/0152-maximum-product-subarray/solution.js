/**
 * @param {number[]} nums
 * @return {number}
 */
var maxProduct = function (nums) {
    let best = nums[0];
    let hi = 1, lo = 1; // largest and smallest product of a subarray ending here
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        const a = hi * x, b = lo * x;
        hi = Math.max(x, a, b);
        lo = Math.min(x, a, b);
        best = Math.max(best, hi);
    }
    // a negative factor times zero gives -0
    return best + 0;
};
