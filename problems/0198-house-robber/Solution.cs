public class Solution
{
    public int Rob(int[] nums)
    {
        int prev = 0, cur = 0;  // best loot without and with the last house considered
        foreach (int x in nums) (prev, cur) = (cur, Math.Max(cur, prev + x));
        return cur;
    }
}
