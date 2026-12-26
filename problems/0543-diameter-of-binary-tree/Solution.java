class Solution {
    public int diameterOfBinaryTree(TreeNode root) {
        // level order; backwards, children come before their parents
        var nodes = new ArrayList<TreeNode>();
        var parent = new ArrayList<Integer>();
        nodes.add(root);
        parent.add(-1);
        for (int i = 0; i < nodes.size(); i++) {
            var node = nodes.get(i);
            if (node.left != null) {
                nodes.add(node.left);
                parent.add(i);
            }
            if (node.right != null) {
                nodes.add(node.right);
                parent.add(i);
            }
        }
        var height = new int[nodes.size()];
        int best = 0;
        for (int i = nodes.size() - 1; i > 0; i--) {
            int p = parent.get(i);
            int arm = height[i] + 1;
            best = Math.max(best, height[p] + arm);
            height[p] = Math.max(height[p], arm);
        }
        return best;
    }
}
