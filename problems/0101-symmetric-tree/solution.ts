function isSymmetric(root: TreeNode | null): boolean {
    const isMirror = (a: TreeNode | null, b: TreeNode | null): boolean => {
        if (!a || !b) return a === b;
        return a.val === b.val && isMirror(a.left, b.right) && isMirror(a.right, b.left);
    };
    return isMirror(root!.left, root!.right);
}
