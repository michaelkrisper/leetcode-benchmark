public class Solution
{
    public int[] TopKFrequent(int[] nums, int k)
    {
        var counts = new int[20001];  // values from -10000 to 10000
        foreach (int x in nums) counts[x + 10000]++;
        var buckets = new List<int>[nums.Length + 1];  // values by frequency
        for (int v = 0; v <= 20000; v++)
        {
            if (counts[v] > 0) (buckets[counts[v]] ??= new List<int>()).Add(v - 10000);
        }
        var res = new List<int>();
        for (int count = nums.Length; res.Count < k; count--)
        {
            if (buckets[count] != null) res.AddRange(buckets[count]);
        }
        return res.ToArray();
    }
}
