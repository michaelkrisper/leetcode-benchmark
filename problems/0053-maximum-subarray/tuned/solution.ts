// @algo One pass like the normal solution, but on prefix sums: it only computes at a new minimum or a new best, everything else is a well predicted comparison
// @in nums Int32Array = Int32Array.from($)
function maxSubArray(nums: Int32Array): number {
    let best = nums[0], low = 0, limit = nums[0] - 1, sum = 0; // only sums outside of low..limit change anything
    for (let i = 0; i < nums.length; i++) {
        sum = sum + nums[i] | 0;
        if (sum > limit) {
            best = sum - low;
            limit = sum;
        }
        if (sum < low) {
            low = sum;
            limit = sum + best;
        }
    }
    return best;
}
