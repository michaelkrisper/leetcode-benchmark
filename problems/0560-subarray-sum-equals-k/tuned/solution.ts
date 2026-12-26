// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
// @in nums Int32Array = Int32Array.from($)
let table = new Uint16Array(0); // kept between calls

function subarraySum(nums: Int32Array, k: number): number {
    let lo = 0, hi = 0, sum = 0, res = 0;
    for (let i = 0; i < nums.length; i++) {
        sum += nums[i];
        if (sum < lo) lo = sum;
        if (sum > hi) hi = sum;
    }
    if (Math.abs(k) > hi - lo) return 0;
    const size = hi - lo + Math.abs(k) + 1;
    if (size > table.length) table = new Uint16Array(size);
    else table.fill(0, 0, size);
    const starts = table; // at sum + k: earlier prefix sums equal to sum
    sum = Math.max(-k, 0) - lo;
    starts[sum + k] = 1;
    for (let i = 0; i < nums.length; i++) {
        sum += nums[i];
        res += starts[sum];
        starts[sum + k]++;
    }
    return res;
}
