class Solution {
    public int maxDepth(TreeNode root) {
        // level by level: recursion could get 10^4 calls deep
        int depth = 0;
        var level = new ArrayList<TreeNode>();
        if (root != null) level.add(root);
        while (!level.isEmpty()) {
            depth++;
            var next = new ArrayList<TreeNode>();
            for (var node : level) {
                if (node.left != null) next.add(node.left);
                if (node.right != null) next.add(node.right);
            }
            level = next;
        }
        return depth;
    }
}
