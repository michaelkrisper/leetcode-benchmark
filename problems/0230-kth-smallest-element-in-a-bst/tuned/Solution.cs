// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root = Lc.Flat($)
public class Solution
{
    static readonly short[] size = new short[10001]; // nodes in the subtree; size[0] = 0: no node

    public int KthSmallest(ReadOnlySpan<FlatNode> tree, int k)
    {
        var size = Solution.size;
        for (int i = tree.Length - 1; i > 0; i--) size[i] = (short)(size[tree[i].Left] + size[tree[i].Right] + 1);
        for (var node = tree[1]; ;)
        {
            int smaller = size[node.Left];
            if (k == smaller + 1) return node.Val;
            if (k <= smaller)
            {
                node = tree[node.Left];
            }
            else
            {
                k -= smaller + 1;
                node = tree[node.Right];
            }
        }
    }
}
