function rightSideView(root: TreeNode | null): number[] {
    const res: number[] = [];
    let level: TreeNode[] = root ? [root] : [];
    while (level.length > 0) {
        res.push(level[level.length - 1].val);
        const next: TreeNode[] = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    return res;
}
