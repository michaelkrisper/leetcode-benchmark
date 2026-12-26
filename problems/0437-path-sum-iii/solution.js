/**
 * @param {TreeNode} root
 * @param {number} targetSum
 * @return {number}
 */
var pathSum = function (root, targetSum) {
    let res = 0;
    const counts = new Map([[0, 1]]); // sums of the paths from the root to the ancestors
    const stack = [[root, 0]];
    while (stack.length > 0) {
        let [node, sum] = stack.pop();
        if (!node) { // marker: subtree of the node with this sum is done
            counts.set(sum, (counts.get(sum) ?? 0) - 1);
            continue;
        }
        sum += node.val;
        res += counts.get(sum - targetSum) ?? 0;
        counts.set(sum, (counts.get(sum) ?? 0) + 1);
        stack.push([null, sum]);
        if (node.left) stack.push([node.left, sum]);
        if (node.right) stack.push([node.right, sum]);
    }
    return res;
};
