/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var findKthLargest = function (nums, k) {
    const counts = new Int32Array(20001); // values from -10000 to 10000
    for (const x of nums) counts[x + 10000]++;
    let v = 20000;
    while (counts[v] < k) k -= counts[v--];
    return v - 10000;
};
