class Solution {
    public void nextPermutation(int[] nums) {
        int i = nums.length - 1;
        while (i > 0 && nums[i - 1] >= nums[i]) i--;
        if (i > 0) {
            int j = nums.length - 1;
            while (nums[j] <= nums[i - 1]) j--;
            swap(nums, i - 1, j);
        }
        for (int lo = i, hi = nums.length - 1; lo < hi; lo++, hi--) swap(nums, lo, hi);
    }

    private static void swap(int[] nums, int i, int j) {
        int x = nums[i];
        nums[i] = nums[j];
        nums[j] = x;
    }
}
