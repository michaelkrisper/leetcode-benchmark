// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root = Lc.Flat($)
public class Solution
{
    public int PathSum(ReadOnlySpan<FlatNode> tree, int targetSum)
    {
        Span<short> depth = stackalloc short[1001]; // 0 = no node
        Span<long> sums = stackalloc long[1002]; // sums[d]: sum of the first d nodes on the path to the current one
        int res = 0;
        depth[1] = 0;
        sums[0] = 0;
        for (int i = 1; i < tree.Length; i++)
        {
            var (val, left, right) = tree[i];
            int d = depth[i];
            long sum = sums[d] + val, start = sum - targetSum;
            foreach (long s in sums[..(d + 1)])
            {
                if (s == start) res++;
            }
            sums[d + 1] = sum;
            depth[left] = depth[right] = (short)(d + 1);
        }
        return res;
    }
}
