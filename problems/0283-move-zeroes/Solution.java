class Solution {
    public void moveZeroes(int[] nums) {
        int pos = 0; // where the next non-zero element goes
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != 0) {
                int x = nums[i];
                nums[i] = nums[pos];
                nums[pos++] = x;
            }
        }
    }
}
