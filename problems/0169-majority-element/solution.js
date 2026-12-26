/**
 * @param {number[]} nums
 * @return {number}
 */
var majorityElement = function (nums) {
    let candidate = 0, votes = 0;
    for (let i = 0; i < nums.length; i++) {
        if (votes === 0) candidate = nums[i];
        votes += nums[i] === candidate ? 1 : -1;
    }
    return candidate;
};
