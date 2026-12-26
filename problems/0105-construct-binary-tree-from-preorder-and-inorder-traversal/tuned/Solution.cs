// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @out = Lc.Tree($)
public class Solution
{
    struct Node
    {
        public int Val;
        public ushort Left, Right;
    }

    public FlatNode[] BuildTree(ReadOnlySpan<int> preorder, ReadOnlySpan<int> inorder)
    {
        // The preorder walk goes down to the left until it reaches the next value of the inorder walk.
        Span<ushort> stack = stackalloc ushort[3001]; // nodes without a right child yet
        var res = new FlatNode[preorder.Length + 1];
        var tree = System.Runtime.InteropServices.MemoryMarshal.Cast<FlatNode, Node>(res);
        int top = 0, j = 0;
        tree[0].Val = int.MinValue;
        stack[0] = 0;
        for (int i = 1; i < tree.Length; i++)
        {
            int parent = 0;
            while (tree[stack[top]].Val == inorder[j])
            {
                parent = stack[top--];
                j++;
            }
            if (parent > 0) tree[parent].Right = (ushort)i;
            else tree[stack[top]].Left = (ushort)i;
            tree[i].Val = preorder[i - 1];
            stack[++top] = (ushort)i;
        }
        return res;
    }
}
