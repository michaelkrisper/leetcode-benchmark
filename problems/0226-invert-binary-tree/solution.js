/**
 * @param {TreeNode} root
 * @return {TreeNode}
 */
var invertTree = function (root) {
    if (root) {
        const left = invertTree(root.left);
        root.left = invertTree(root.right);
        root.right = left;
    }
    return root;
};
