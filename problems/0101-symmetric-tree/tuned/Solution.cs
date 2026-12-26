// @algo Tree as an array with indices instead of pointers (parents before children): one pass through the left half, every node knows its mirror node and hands it on to the children
// @in root = Lc.Flat($)
public class Solution
{
    public bool IsSymmetric(ReadOnlySpan<FlatNode> tree)
    {
        Span<ushort> mirror = stackalloc ushort[1001]; // opposite node; 0 = no node
        var root = tree[1];
        int end = root.Right > 0 ? root.Right : tree.Length; // the left half are the nodes 2..end-1
        bool ok = (root.Left == 0) == (root.Right == 0);
        mirror[root.Left] = root.Right;
        for (int i = 2; i < end; i++)
        {
            FlatNode a = tree[i], b = tree[mirror[i]];
            ok &= a.Val == b.Val & (a.Left == 0) == (b.Right == 0) & (a.Right == 0) == (b.Left == 0);
            mirror[a.Left] = b.Right;
            mirror[a.Right] = b.Left;
        }
        return ok;
    }
}
