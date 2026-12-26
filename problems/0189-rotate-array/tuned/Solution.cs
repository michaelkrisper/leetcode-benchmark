// @algo Same as the normal solution: Array.Reverse uses SIMD and is as fast as one block copy
public class Solution
{
    public void Rotate(int[] nums, int k)
    {
        k %= nums.Length;
        Array.Reverse(nums);
        Array.Reverse(nums, 0, k);
        Array.Reverse(nums, k, nums.Length - k);
    }
}
