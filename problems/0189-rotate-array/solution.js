/**
 * @param {number[]} nums
 * @param {number} k
 * @return {void} Do not return anything, modify nums in-place instead.
 */
var rotate = function (nums, k) {
    const reverse = (lo, hi) => {
        for (; lo < hi; lo++, hi--) {
            const t = nums[lo];
            nums[lo] = nums[hi];
            nums[hi] = t;
        }
    };
    k %= nums.length;
    reverse(0, nums.length - 1);
    reverse(0, k - 1);
    reverse(k, nums.length - 1);
};
