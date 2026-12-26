public class Solution
{
    public void Flatten(TreeNode root)
    {
        for (var cur = root; cur != null; cur = cur.right)
        {
            if (cur.left == null) continue;
            // the right subtree follows the last pre-order node of the left subtree
            var last = cur.left;
            while (last.right != null) last = last.right;
            last.right = cur.right;
            cur.right = cur.left;
            cur.left = null;
        }
    }
}
