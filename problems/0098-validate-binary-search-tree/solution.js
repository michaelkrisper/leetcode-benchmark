/**
 * @param {TreeNode} root
 * @return {boolean}
 */
var isValidBST = function (root) {
    // in-order values must increase; iterative because the tree can be 10^4 levels deep
    let prev = -Infinity;
    const stack = [];
    let cur = root;
    while (cur || stack.length > 0) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        if (cur.val <= prev) return false;
        prev = cur.val;
        cur = cur.right;
    }
    return true;
};
