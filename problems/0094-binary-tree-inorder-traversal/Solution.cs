public class Solution
{
    public IList<int> InorderTraversal(TreeNode root)
    {
        var res = new List<int>();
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
            res.Add(cur.val);
            cur = cur.right;
        }
        return res;
    }
}
