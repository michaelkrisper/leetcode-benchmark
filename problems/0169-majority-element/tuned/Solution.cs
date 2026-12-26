// @algo Guesses a random element and counts it with SIMD: two tries are enough on average, because more than half of the elements are equal
public class Solution
{
    public int MajorityElement(ReadOnlySpan<int> nums)
    {
        while (true)
        {
            int x = nums[Random.Shared.Next(nums.Length)];
            if (nums.Count(x) > nums.Length / 2) return x;
        }
    }
}
