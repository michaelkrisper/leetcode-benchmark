// @algo Runs from both ends in one loop: the best product always starts or ends at a border or a zero; rarely taken comparisons instead of Math.Max
public class Solution
{
    public int MaxProduct(ReadOnlySpan<int> nums)
    {
        int left = 1, right = 1, best = nums[0]; // products since the last zero from both ends
        for (int i = 0, j = nums.Length - 1; i < nums.Length && j >= 0; i++, j--)
        {
            left *= nums[i];
            right *= nums[j];
            if (left > best) best = left;
            if (right > best) best = right;
            if (left == 0) left = 1;
            if (right == 0) right = 1;
        }
        return best;
    }
}
