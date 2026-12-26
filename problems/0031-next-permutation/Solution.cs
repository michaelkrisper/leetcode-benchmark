public class Solution
{
    public void NextPermutation(int[] nums)
    {
        int i = nums.Length - 1;
        while (i > 0 && nums[i - 1] >= nums[i]) i--;
        if (i > 0)
        {
            int j = nums.Length - 1;
            while (nums[j] <= nums[i - 1]) j--;
            (nums[i - 1], nums[j]) = (nums[j], nums[i - 1]);
        }
        Array.Reverse(nums, i, nums.Length - i);
    }
}
