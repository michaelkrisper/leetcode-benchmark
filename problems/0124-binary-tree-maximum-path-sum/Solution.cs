public class Solution
{
    public int MaxPathSum(TreeNode root)
    {
        int best = root.val;
        var gains = new Stack<int>();  // best downward path sum (at least 0) of every finished subtree
        var stack = new Stack<(TreeNode node, bool done)>();
        stack.Push((root, false));
        while (stack.Count > 0)
        {
            var (node, done) = stack.Pop();
            if (node == null)
            {
                gains.Push(0);
            }
            else if (!done)
            {
                stack.Push((node, true));
                stack.Push((node.right, false));
                stack.Push((node.left, false));
            }
            else
            {
                int right = gains.Pop();
                int left = gains.Pop();
                best = Math.Max(best, node.val + left + right);
                gains.Push(Math.Max(0, node.val + Math.Max(left, right)));
            }
        }
        return best;
    }
}
