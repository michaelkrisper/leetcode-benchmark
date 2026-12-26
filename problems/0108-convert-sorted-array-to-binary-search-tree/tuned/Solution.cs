// @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
// @out = Lc.Tree($)
public class Solution
{
    static readonly (ushort From, ushort Size)[] part = new (ushort, ushort)[10001]; // numbers of the subtree; 0 = no node

    public FlatNode[] SortedArrayToBST(ReadOnlySpan<int> nums)
    {
        var part = Solution.part;
        var tree = new FlatNode[nums.Length + 1];
        part[1] = (0, (ushort)nums.Length);
        for (int i = 1; i < tree.Length; i++)
        {
            var (from, size) = part[i];
            int smaller = size / 2, larger = size - 1 - smaller;
            int left = smaller > 0 ? i + 1 : 0, right = larger > 0 ? i + 1 + smaller : 0;
            tree[i] = new(nums[from + smaller], (ushort)left, (ushort)right);
            part[left] = (from, (ushort)smaller);
            part[right] = ((ushort)(from + smaller + 1), (ushort)larger);
        }
        return tree;
    }
}
