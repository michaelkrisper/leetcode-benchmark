class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        var res = new ArrayList<Integer>();
        var stack = new ArrayDeque<TreeNode>();
        var cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            res.add(cur.val);
            cur = cur.right;
        }
        return res;
    }
}
