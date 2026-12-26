/**
 * @param {TreeNode} root
 * @return {number}
 */
var diameterOfBinaryTree = function (root) {
    // level order; backwards, children come before their parents
    const nodes = [root];
    const parent = [-1];
    for (let i = 0; i < nodes.length; i++) {
        const node = nodes[i];
        if (node.left) {
            nodes.push(node.left);
            parent.push(i);
        }
        if (node.right) {
            nodes.push(node.right);
            parent.push(i);
        }
    }
    const height = new Array(nodes.length).fill(0);
    let best = 0;
    for (let i = nodes.length - 1; i > 0; i--) {
        const p = parent[i];
        const arm = height[i] + 1;
        best = Math.max(best, height[p] + arm);
        height[p] = Math.max(height[p], arm);
    }
    return best;
};
