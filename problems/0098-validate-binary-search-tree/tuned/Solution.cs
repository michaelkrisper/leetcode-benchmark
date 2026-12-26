// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root = Lc.Flat($)
public class Solution
{
    static readonly (long Low, long High)[] range = new (long, long)[10001]; // allowed values, exclusive; 0 = no node

    public bool IsValidBST(ReadOnlySpan<FlatNode> tree)
    {
        var range = Solution.range;
        bool ok = true;
        range[1] = (long.MinValue, long.MaxValue);
        for (int i = 1; i < tree.Length; i++)
        {
            var (val, left, right) = tree[i];
            var (low, high) = range[i];
            ok &= low < val & val < high;
            range[left] = (low, val);
            range[right] = (val, high);
        }
        return ok;
    }
}
