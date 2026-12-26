/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
var maxSlidingWindow = function (nums, k) {
    const window = []; // indices with decreasing values, the one at head is the maximum
    let head = 0;
    const res = [];
    for (let i = 0; i < nums.length; i++) {
        while (window.length > head && nums[window[window.length - 1]] <= nums[i]) window.pop();
        window.push(i);
        if (window[head] === i - k) head++;
        if (i >= k - 1) res.push(nums[window[head]]);
    }
    return res;
};
