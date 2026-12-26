public class Solution
{
    public void MoveZeroes(int[] nums)
    {
        int pos = 0;  // where the next non-zero element goes
        for (int i = 0; i < nums.Length; i++)
        {
            if (nums[i] != 0)
            {
                (nums[i], nums[pos]) = (nums[pos], nums[i]);
                pos++;
            }
        }
    }
}
