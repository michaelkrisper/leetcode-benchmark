/**
 * @param {TreeNode} root
 * @return {boolean}
 */
var isSymmetric = function (root) {
    const isMirror = (a, b) => {
        if (!a || !b) return a === b;
        return a.val === b.val && isMirror(a.left, b.right) && isMirror(a.right, b.left);
    };
    return isMirror(root.left, root.right);
};
