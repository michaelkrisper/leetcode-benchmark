public class Solution
{
    public int FindKthLargest(int[] nums, int k)
    {
        var counts = new int[20001];  // values from -10000 to 10000
        foreach (int x in nums) counts[x + 10000]++;
        int v = 20000;
        while (counts[v] < k) k -= counts[v--];
        return v - 10000;
    }
}
