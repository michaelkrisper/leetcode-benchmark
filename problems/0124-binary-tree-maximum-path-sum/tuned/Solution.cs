// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root = Lc.Flat($)
public class Solution
{
    static readonly int[] gain = new int[30001]; // best path down from the node, at least 0; gain[0] = 0: no node

    public int MaxPathSum(ReadOnlySpan<FlatNode> tree)
    {
        var gain = Solution.gain;
        int best = int.MinValue;
        for (int i = tree.Length - 1; i > 0; i--)
        {
            var node = tree[i];
            int left = gain[node.Left], right = gain[node.Right];
            gain[i] = Math.Max(0, node.Val + Math.Max(left, right));
            best = Math.Max(best, node.Val + left + right);
        }
        return best;
    }
}
