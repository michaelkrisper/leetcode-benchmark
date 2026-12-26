public class Solution
{
    public int KthSmallest(TreeNode root, int k)
    {
        var stack = new Stack<TreeNode>();
        var node = root;
        while (true)
        {
            for (; node != null; node = node.left) stack.Push(node);
            node = stack.Pop();
            if (--k == 0) return node.val;
            node = node.right;
        }
    }
}
