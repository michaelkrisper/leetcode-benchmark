public class Solution
{
    public int SubarraySum(int[] nums, int k)
    {
        var counts = new Dictionary<int, int> { [0] = 1 };  // how often each prefix sum occurred
        int total = 0, res = 0;
        foreach (int x in nums)
        {
            total += x;
            res += counts.GetValueOrDefault(total - k);
            counts[total] = counts.GetValueOrDefault(total) + 1;
        }
        return res;
    }
}
