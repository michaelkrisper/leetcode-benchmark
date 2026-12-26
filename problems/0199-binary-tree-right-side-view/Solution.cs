public class Solution
{
    public IList<int> RightSideView(TreeNode root)
    {
        var res = new List<int>();
        var level = new List<TreeNode>();
        if (root != null) level.Add(root);
        while (level.Count > 0)
        {
            res.Add(level[^1].val);
            var next = new List<TreeNode>();
            foreach (var node in level)
            {
                if (node.left != null) next.Add(node.left);
                if (node.right != null) next.Add(node.right);
            }
            level = next;
        }
        return res;
    }
}
