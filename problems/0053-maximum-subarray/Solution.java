class Solution {
    public int maxSubArray(int[] nums) {
        int best = nums[0];
        int cur = 0;
        for (int x : nums) {
            cur = Math.max(cur, 0) + x;
            best = Math.max(best, cur);
        }
        return best;
    }
}
