public class Solution
{
    public TreeNode BuildTree(int[] preorder, int[] inorder)
    {
        var root = new TreeNode(preorder[0]);
        var stack = new Stack<TreeNode>();  // nodes whose right subtree is still open
        stack.Push(root);
        int j = 0;
        for (int i = 1; i < preorder.Length; i++)
        {
            var node = new TreeNode(preorder[i]);
            var parent = stack.Peek();
            if (parent.val != inorder[j])
            {
                parent.left = node;
            }
            else
            {
                while (stack.Count > 0 && stack.Peek().val == inorder[j])
                {
                    parent = stack.Pop();
                    j++;
                }
                parent.right = node;
            }
            stack.Push(node);
        }
        return root;
    }
}
