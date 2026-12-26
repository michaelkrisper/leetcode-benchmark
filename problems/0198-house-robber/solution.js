/**
 * @param {number[]} nums
 * @return {number}
 */
var rob = function (nums) {
    let prev = 0, cur = 0; // best loot without and with the last house considered
    for (let i = 0; i < nums.length; i++) {
        const next = Math.max(cur, prev + nums[i]);
        prev = cur;
        cur = next;
    }
    return cur;
};
