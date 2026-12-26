class Solution {
    public int kthSmallest(TreeNode root, int k) {
        var stack = new ArrayDeque<TreeNode>();
        var node = root;
        while (true) {
            for (; node != null; node = node.left) stack.push(node);
            node = stack.pop();
            if (--k == 0) return node.val;
            node = node.right;
        }
    }
}
