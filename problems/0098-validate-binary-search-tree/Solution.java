class Solution {
    public boolean isValidBST(TreeNode root) {
        // in-order values must increase; iterative because the tree can be 10^4 levels deep
        long prev = Long.MIN_VALUE;
        var stack = new ArrayDeque<TreeNode>();
        var cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            if (cur.val <= prev) return false;
            prev = cur.val;
            cur = cur.right;
        }
        return true;
    }
}
