// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root = Lc.Flat($)
public class Solution
{
    static readonly short[] height = new short[10001]; // height[0] = 0: no node

    public int DiameterOfBinaryTree(ReadOnlySpan<FlatNode> tree)
    {
        var height = Solution.height;
        int best = 0;
        for (int i = tree.Length - 1; i > 0; i--)
        {
            int left = height[tree[i].Left], right = height[tree[i].Right];
            height[i] = (short)(Math.Max(left, right) + 1);
            best = Math.Max(best, left + right);
        }
        return best;
    }
}
