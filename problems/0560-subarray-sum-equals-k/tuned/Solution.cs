// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
public class Solution
{
    static ushort[] table = []; // kept between calls

    public int SubarraySum(ReadOnlySpan<int> nums, int k)
    {
        int lo = 0, hi = 0, sum = 0, res = 0;
        foreach (int x in nums)
        {
            sum += x;
            lo = Math.Min(lo, sum);
            hi = Math.Max(hi, sum);
        }
        if (Math.Abs(k) > hi - lo) return 0;
        int size = hi - lo + Math.Abs(k) + 1;
        if (size > table.Length) table = new ushort[size];
        var starts = table.AsSpan(0, size); // at sum + k: earlier prefix sums equal to sum
        starts.Clear();
        sum = -lo + Math.Max(-k, 0);
        starts[sum + k] = 1;
        foreach (int x in nums)
        {
            sum += x;
            res += starts[sum];
            starts[sum + k]++;
        }
        return res;
    }
}
