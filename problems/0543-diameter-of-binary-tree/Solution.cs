public class Solution
{
    public int DiameterOfBinaryTree(TreeNode root)
    {
        // level order; backwards, children come before their parents
        var nodes = new List<TreeNode> { root };
        var parent = new List<int> { -1 };
        for (int i = 0; i < nodes.Count; i++)
        {
            var node = nodes[i];
            if (node.left != null)
            {
                nodes.Add(node.left);
                parent.Add(i);
            }
            if (node.right != null)
            {
                nodes.Add(node.right);
                parent.Add(i);
            }
        }
        var height = new int[nodes.Count];
        int best = 0;
        for (int i = nodes.Count - 1; i > 0; i--)
        {
            int p = parent[i];
            int arm = height[i] + 1;
            best = Math.Max(best, height[p] + arm);
            height[p] = Math.Max(height[p], arm);
        }
        return best;
    }
}
