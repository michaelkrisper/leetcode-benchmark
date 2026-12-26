class Solution {
    public void rotate(int[] nums, int k) {
        k %= nums.length;
        reverse(nums, 0, nums.length);
        reverse(nums, 0, k);
        reverse(nums, k, nums.length);
    }

    private static void reverse(int[] nums, int from, int to) {
        for (int lo = from, hi = to - 1; lo < hi; lo++, hi--) {
            int x = nums[lo];
            nums[lo] = nums[hi];
            nums[hi] = x;
        }
    }
}
