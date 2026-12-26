class Solution {
    bool isMirror(const TreeNode* a, const TreeNode* b) {
        if (!a || !b) return a == b;
        return a->val == b->val && isMirror(a->left, b->right) && isMirror(a->right, b->left);
    }

public:
    bool isSymmetric(TreeNode* root) {
        return isMirror(root->left, root->right);
    }
};
