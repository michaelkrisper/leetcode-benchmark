/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 */
var topKFrequent = function (nums, k) {
    const counts = new Int32Array(20001); // values from -10000 to 10000
    for (const x of nums) counts[x + 10000]++;
    const buckets = new Array(nums.length + 1); // values by frequency
    for (let v = 0; v <= 20000; v++) if (counts[v] > 0) (buckets[counts[v]] ??= []).push(v - 10000);
    const res = [];
    for (let count = nums.length; res.length < k; count--) {
        if (buckets[count]) res.push(...buckets[count]);
    }
    return res;
};
