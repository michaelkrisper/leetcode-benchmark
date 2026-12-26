public class Solution
{
    public int[] TopKFrequent(int[] nums, int k)
    {
        var counts = new Dictionary<int, int>();
        foreach (int x in nums) counts[x] = counts.GetValueOrDefault(x) + 1;
        var buckets = new List<int>[nums.Length + 1];  // values by frequency
        foreach (var (x, count) in counts) (buckets[count] ??= new List<int>()).Add(x);
        var res = new List<int>();
        for (int count = nums.Length; res.Count < k; count--)
        {
            if (buckets[count] != null) res.AddRange(buckets[count]);
        }
        return res.ToArray();
    }
}
