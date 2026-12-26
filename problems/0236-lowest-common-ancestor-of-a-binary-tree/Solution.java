class Solution {
    private record Visit(TreeNode node, int step) {} // step = children already visited

    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        // Depth-first with an explicit path. Once the first node is found, res is its deepest
        // ancestor that is still on the path; the second node must be below it.
        var path = new ArrayDeque<Visit>();
        path.push(new Visit(root, 0));
        TreeNode res = null;
        while (!path.isEmpty()) {
            var top = path.pop();
            var node = top.node;
            if (top.step == 0 && (node == p || node == q)) {
                if (res != null) return res;
                res = node;
            }
            if (top.step == 2) {
                if (node == res) res = path.isEmpty() ? null : path.peek().node;
                continue;
            }
            path.push(new Visit(node, top.step + 1));
            var child = top.step == 0 ? node.left : node.right;
            if (child != null) path.push(new Visit(child, 0));
        }
        return res;
    }
}
