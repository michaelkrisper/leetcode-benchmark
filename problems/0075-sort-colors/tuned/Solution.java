// @algo Counts the three values without branches and refills the array instead of swapping elements
class Solution {
    public void sortColors(int[] nums) {
        int sum = 0, twos = 0;
        for (int i = 0; i < nums.length; i++) sum += nums[i];
        for (int i = 0; i < nums.length; i++) twos += nums[i] >> 1;
        int ones = sum - 2 * twos, zeros = nums.length - ones - twos;
        Arrays.fill(nums, 0, zeros, 0);
        Arrays.fill(nums, zeros, zeros + ones, 1);
        Arrays.fill(nums, zeros + ones, nums.length, 2);
    }
}
