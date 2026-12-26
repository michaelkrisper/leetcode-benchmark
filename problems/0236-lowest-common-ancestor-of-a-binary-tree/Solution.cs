public class Solution
{
    public TreeNode LowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q)
    {
        // Depth-first with an explicit path. Once the first node is found, res is its deepest
        // ancestor that is still on the path; the second node must be below it.
        var path = new Stack<(TreeNode node, int step)>();  // step = children already visited
        path.Push((root, 0));
        TreeNode res = null;
        while (path.TryPop(out var top))
        {
            var (node, step) = top;
            if (step == 0 && (node == p || node == q))
            {
                if (res != null) return res;
                res = node;
            }
            if (step == 2)
            {
                if (node == res) res = path.Count > 0 ? path.Peek().node : null;
                continue;
            }
            path.Push((node, step + 1));
            var child = step == 0 ? node.left : node.right;
            if (child != null) path.Push((child, 0));
        }
        return res;
    }
}
