/**
 * @param {number[]} nums
 * @return {number}
 */
var maxSubArray = function (nums) {
    let best = nums[0];
    let cur = 0;
    for (let i = 0; i < nums.length; i++) {
        cur = Math.max(cur, 0) + nums[i];
        best = Math.max(best, cur);
    }
    return best;
};
