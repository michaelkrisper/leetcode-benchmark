public class Solution
{
    public bool IsSymmetric(TreeNode root)
    {
        return IsMirror(root.left, root.right);
    }

    private static bool IsMirror(TreeNode a, TreeNode b)
    {
        if (a == null || b == null) return a == b;
        return a.val == b.val && IsMirror(a.left, b.right) && IsMirror(a.right, b.left);
    }
}
