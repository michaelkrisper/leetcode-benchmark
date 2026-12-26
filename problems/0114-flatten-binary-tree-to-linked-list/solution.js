/**
 * @param {TreeNode} root
 * @return {void} Do not return anything, modify root in-place instead.
 */
var flatten = function (root) {
    for (let cur = root; cur; cur = cur.right) {
        if (!cur.left) continue;
        // the right subtree follows the last pre-order node of the left subtree
        let last = cur.left;
        while (last.right) last = last.right;
        last.right = cur.right;
        cur.right = cur.left;
        cur.left = null;
    }
};
