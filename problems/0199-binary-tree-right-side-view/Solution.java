class Solution {
    public List<Integer> rightSideView(TreeNode root) {
        var res = new ArrayList<Integer>();
        var level = new ArrayList<TreeNode>();
        if (root != null) level.add(root);
        while (!level.isEmpty()) {
            res.add(level.getLast().val);
            var next = new ArrayList<TreeNode>();
            for (var node : level) {
                if (node.left != null) next.add(node.left);
                if (node.right != null) next.add(node.right);
            }
            level = next;
        }
        return res;
    }
}
