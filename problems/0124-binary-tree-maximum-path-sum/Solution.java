class Solution {
    public int maxPathSum(TreeNode root) {
        // level order; backwards, children come before their parents
        var nodes = new ArrayList<TreeNode>();
        var parent = new ArrayList<Integer>();
        nodes.add(root);
        parent.add(0);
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
        int best = root.val;
        // best downward path sums (at least 0) of the children: larger one and sum of both
        var larger = new int[nodes.size()];
        var both = new int[nodes.size()];
        for (int i = nodes.size() - 1; i >= 0; i--) {
            int val = nodes.get(i).val;
            best = Math.max(best, val + both[i]);
            int gain = Math.max(0, val + larger[i]);
            int p = parent.get(i);
            larger[p] = Math.max(larger[p], gain);
            both[p] += gain;
        }
        return best;
    }
}
