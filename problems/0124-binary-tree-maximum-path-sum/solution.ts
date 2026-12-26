function maxPathSum(root: TreeNode | null): number {
    let best = -Infinity;
    const gains: number[] = []; // best downward path sum (at least 0) of every finished subtree
    const stack: [TreeNode | null, boolean][] = [[root, false]];
    while (stack.length > 0) {
        const [node, done] = stack.pop()!;
        if (!node) {
            gains.push(0);
        } else if (!done) {
            stack.push([node, true], [node.right, false], [node.left, false]);
        } else {
            const right = gains.pop()!;
            const left = gains.pop()!;
            best = Math.max(best, node.val + left + right);
            gains.push(Math.max(0, node.val + Math.max(left, right)));
        }
    }
    return best;
}
