// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root = Lc.Flat($)
public class Solution
{
    public int MaxDepth(ReadOnlySpan<FlatNode> tree)
    {
        Span<short> depth = stackalloc short[10001]; // 0 = no node
        int best = 0;
        depth[1] = 1;
        for (int i = 1; i < tree.Length; i++)
        {
            int d = depth[i];
            best = Math.Max(best, d);
            depth[tree[i].Left] = depth[tree[i].Right] = (short)(d + 1);
        }
        return best;
    }
}
