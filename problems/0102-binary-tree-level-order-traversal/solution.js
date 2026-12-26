/**
 * @param {TreeNode} root
 * @return {number[][]}
 */
var levelOrder = function (root) {
    const res = [];
    let queue = root ? [root] : [];
    while (queue.length > 0) {
        const level = [];
        const next = []; // a second array instead of shift(), which is O(n)
        for (const node of queue) {
            level.push(node.val);
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        res.push(level);
        queue = next;
    }
    return res;
};
