/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number}
 */
var search = function (nums, target) {
    let lo = 0, hi = nums.length;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        const x = nums[mid];
        if (x === target) return mid;
        if (nums[lo] <= x) { // left part is sorted
            if (nums[lo] <= target && target < x) hi = mid;
            else lo = mid + 1;
        } else if (x < target && target <= nums[hi - 1]) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return -1;
};
