/**
 * @param {number[]} nums
 * @return {number}
 */
var jump = function (nums) {
    let jumps = 0, end = 0, farthest = 0;
    for (let i = 0; i < nums.length - 1; i++) {
        farthest = Math.max(farthest, i + nums[i]);
        if (i === end) { // everything reachable with the current number of jumps is seen
            jumps++;
            end = farthest;
        }
    }
    return jumps;
};
