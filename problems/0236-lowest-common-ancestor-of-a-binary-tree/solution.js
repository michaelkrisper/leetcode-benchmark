/**
 * @param {TreeNode} root
 * @param {TreeNode} p
 * @param {TreeNode} q
 * @return {TreeNode}
 */
var lowestCommonAncestor = function (root, p, q) {
    // Depth-first with an explicit path. Once the first node is found, res is its deepest
    // ancestor that is still on the path; the second node must be below it.
    const path = [root];
    const steps = [0]; // children already visited
    let res = null;
    while (path.length) {
        const node = path[path.length - 1], step = steps[steps.length - 1];
        if (step === 0 && (node === p || node === q)) {
            if (res) return res;
            res = node;
        }
        if (step === 2) {
            path.pop();
            steps.pop();
            if (node === res) res = path[path.length - 1] ?? null;
            continue;
        }
        steps[steps.length - 1]++;
        const child = step === 0 ? node.left : node.right;
        if (child) {
            path.push(child);
            steps.push(0);
        }
    }
    return res;
};
