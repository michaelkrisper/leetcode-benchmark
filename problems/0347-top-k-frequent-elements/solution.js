/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
var topKFrequent = function (nums, k) {
    const counts = new Map();
    for (const x of nums) counts.set(x, (counts.get(x) ?? 0) + 1);
    const buckets = new Array(nums.length + 1); // values by frequency
    for (const [x, count] of counts) (buckets[count] ??= []).push(x);
    const res = [];
    for (let count = nums.length; res.length < k; count--) {
        if (buckets[count]) res.push(...buckets[count]);
    }
    return res;
};
