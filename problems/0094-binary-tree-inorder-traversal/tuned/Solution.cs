// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root = Lc.Flat($)
public class Solution
{
    public int[] InorderTraversal(ReadOnlySpan<FlatNode> tree)
    {
        Span<int> size = stackalloc int[128], start = stackalloc int[128]; // nodes in the subtree, position of its first value; 0 = no node
        size[0] = start[1] = 0;
        var res = new int[tree.Length - 1];
        for (int i = tree.Length - 1; i > 0; i--) size[i] = size[tree[i].Left] + size[tree[i].Right] + 1;
        for (int i = 1; i < tree.Length; i++)
        {
            var node = tree[i];
            int first = start[i], at = first + size[node.Left];
            res[at] = node.Val;
            start[node.Left] = first;
            start[node.Right] = at + 1;
        }
        return res;
    }
}
