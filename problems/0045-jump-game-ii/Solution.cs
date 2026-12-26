public class Solution
{
    public int Jump(int[] nums)
    {
        int jumps = 0, end = 0, farthest = 0;
        for (int i = 0; i < nums.Length - 1; i++)
        {
            farthest = Math.Max(farthest, i + nums[i]);
            if (i == end)  // everything reachable with the current number of jumps is seen
            {
                jumps++;
                end = farthest;
            }
        }
        return jumps;
    }
}
