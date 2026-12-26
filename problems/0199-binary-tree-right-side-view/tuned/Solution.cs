// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root = Lc.Flat($)
public class Solution
{
    public int[] RightSideView(ReadOnlySpan<FlatNode> tree)
    {
        Span<byte> depth = stackalloc byte[101]; // 0 = no node
        Span<int> view = stackalloc int[101];
        int levels = 0;
        depth[1] = 0;
        for (int i = 1; i < tree.Length; i++)
        {
            var node = tree[i];
            int d = depth[i];
            view[d] = node.Val;
            levels = Math.Max(levels, d + 1);
            depth[node.Left] = depth[node.Right] = (byte)(d + 1);
        }
        return view[..levels].ToArray();
    }
}
