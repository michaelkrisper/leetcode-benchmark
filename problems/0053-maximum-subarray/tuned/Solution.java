// @algo One pass like the normal solution, but on prefix sums: it only computes at a new minimum or a new best, everything else is a well predicted comparison
class Solution {
    public int maxSubArray(int[] nums) {
        int best = nums[0], low = 0, limit = nums[0] - 1, sum = 0; // only sums outside of low..limit change anything
        for (int x : nums) {
            sum += x;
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
}
