/**
 * @param {number[]} nums
 * @return {number[][]}
 */
var permute = function (nums) {
    const res = [];
    const swap = (a, b) => {
        const t = nums[a];
        nums[a] = nums[b];
        nums[b] = t;
    };
    const place = (pos) => {
        if (pos === nums.length) {
            res.push(nums.slice());
            return;
        }
        for (let i = pos; i < nums.length; i++) {
            swap(pos, i);
            place(pos + 1);
            swap(pos, i);
        }
    };
    place(0);
    return res;
};
