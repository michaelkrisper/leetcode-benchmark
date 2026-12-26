// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
public class Solution
{
    const int Limit = 10000, Step = 512;

    public int[] TopKFrequent(ReadOnlySpan<int> nums, int k)
    {
        Span<int> freq = stackalloc int[2 * Limit + 1], classes = stackalloc int[100000 / Step + 1], exact = stackalloc int[Step];
        foreach (int x in nums) freq[x + Limit]++;
        // k-th largest frequency: first its class, then the exact value
        foreach (int x in freq) classes[(int)((uint)x / Step)]++;
        int c = classes.Length - 1, f = Step - 1, rest = k;
        while (classes[c] < rest) rest -= classes[c--];
        foreach (int x in freq)
        {
            uint offset = (uint)(x - c * Step);
            if (offset < (uint)exact.Length) exact[(int)offset]++;
        }
        while (exact[f] < rest) rest -= exact[f--];
        int least = c * Step + f, n = 0;
        var res = new int[k];
        for (int v = 0; v < freq.Length; v++)
        {
            if (freq[v] >= least) res[n++] = v - Limit;
        }
        return res;
    }
}
