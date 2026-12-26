class Solution {
    public int maxProduct(int[] nums) {
        int best = nums[0];
        int hi = 1, lo = 1; // largest and smallest product of a subarray ending here
        for (int x : nums) {
            if (x < 0) {
                int old = hi;
                hi = lo;
                lo = old;
            }
            hi = Math.max(x, hi * x);
            lo = Math.min(x, lo * x);
            best = Math.max(best, hi);
        }
        return best;
    }
}
