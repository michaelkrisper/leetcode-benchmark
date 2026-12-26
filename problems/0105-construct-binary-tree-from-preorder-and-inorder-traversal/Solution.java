class Solution {
    public TreeNode buildTree(int[] preorder, int[] inorder) {
        var root = new TreeNode(preorder[0]);
        var stack = new ArrayDeque<TreeNode>(); // nodes whose right subtree is still open
        stack.push(root);
        int j = 0;
        for (int i = 1; i < preorder.length; i++) {
            var node = new TreeNode(preorder[i]);
            var parent = stack.peek();
            if (parent.val != inorder[j]) {
                parent.left = node;
            } else {
                while (!stack.isEmpty() && stack.peek().val == inorder[j]) {
                    parent = stack.pop();
                    j++;
                }
                parent.right = node;
            }
            stack.push(node);
        }
        return root;
    }
}
