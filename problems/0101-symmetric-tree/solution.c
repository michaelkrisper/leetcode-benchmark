static bool isMirror(const struct TreeNode* a, const struct TreeNode* b) {
    if (!a || !b) return a == b;
    return a->val == b->val && isMirror(a->left, b->right) && isMirror(a->right, b->left);
}

bool isSymmetric(struct TreeNode* root) {
    return isMirror(root->left, root->right);
}
