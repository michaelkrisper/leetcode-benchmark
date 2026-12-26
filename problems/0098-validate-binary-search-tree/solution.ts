function isValidBST(root: TreeNode | null): boolean {
    // in-order values must increase; iterative because the tree can be 10^4 levels deep
    let prev = -Infinity;
    const stack: TreeNode[] = [];
    let cur = root;
    while (cur || stack.length > 0) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop()!;
        if (cur.val <= prev) return false;
        prev = cur.val;
        cur = cur.right;
    }
    return true;
}
