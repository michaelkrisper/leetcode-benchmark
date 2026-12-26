/**
 * @param {number[]} nums
 * @return {void} Do not return anything, modify nums in-place instead.
 */
var sortColors = function (nums) {
    let lo = 0, i = 0, hi = nums.length; // zeros before lo, twos from hi on
    while (i < hi) {
        if (nums[i] === 0) {
            nums[i++] = nums[lo];
            nums[lo++] = 0;
        } else if (nums[i] === 2) {
            nums[i] = nums[--hi];
            nums[hi] = 2;
        } else {
            i++;
        }
    }
};
