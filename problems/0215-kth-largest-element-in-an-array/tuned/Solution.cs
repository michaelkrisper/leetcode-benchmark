// @algo Counting instead of sorting: one pass into an array of 20001 counters
public class Solution
{
    public int FindKthLargest(ReadOnlySpan<int> nums, int k)
    {
        const int Limit = 10000;
        Span<int> counts = stackalloc int[2 * Limit + 1];
        counts.Clear();
        foreach (int x in nums) counts[x + Limit]++;
        int v = Limit;
        while (counts[v + Limit] < k) k -= counts[v-- + Limit];
        return v;
    }
}
