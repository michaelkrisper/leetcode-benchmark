public class Solution
{
    public bool IsValidBST(TreeNode root)
    {
        // in-order values must increase; iterative because the tree can be 10^4 levels deep
        long prev = long.MinValue;
        var stack = new Stack<TreeNode>();
        var cur = root;
        while (cur != null || stack.Count > 0)
        {
            while (cur != null)
            {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            if (cur.val <= prev) return false;
            prev = cur.val;
            cur = cur.right;
        }
        return true;
    }
}
