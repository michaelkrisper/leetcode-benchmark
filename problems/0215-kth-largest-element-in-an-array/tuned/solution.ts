// @algo Counting instead of sorting: one pass into an array of 20001 counters
// @in nums Int32Array = Int32Array.from($)
const LIMIT = 10000;
const counts = new Int32Array(2 * LIMIT + 1);

function findKthLargest(nums: Int32Array, k: number): number {
    counts.fill(0);
    for (let i = 0; i < nums.length; i++) counts[nums[i] + LIMIT]++;
    let v = LIMIT;
    while (counts[v + LIMIT] < k) k -= counts[v-- + LIMIT];
    return v;
}
