/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var subarraySum = function (nums, k) {
    const counts = new Map([[0, 1]]); // how often each prefix sum occurred
    let total = 0, res = 0;
    for (const x of nums) {
        total += x;
        res += counts.get(total - k) ?? 0;
        counts.set(total, (counts.get(total) ?? 0) + 1);
    }
    return res;
};
