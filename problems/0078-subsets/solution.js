/**
 * @param {number[]} nums
 * @return {number[][]}
 */
var subsets = function (nums) {
    const res = [];
    const path = [];
    const extend = (start) => {
        res.push(path.slice());
        for (let i = start; i < nums.length; i++) {
            path.push(nums[i]);
            extend(i + 1);
            path.pop();
        }
    };
    extend(0);
    return res;
};
