class Solution {
public:
    void flatten(TreeNode* root) {
        for (TreeNode* cur = root; cur; cur = cur->right) {
            if (!cur->left) continue;
            // the right subtree follows the last pre-order node of the left subtree
            TreeNode* last = cur->left;
            while (last->right) last = last->right;
            last->right = cur->right;
            cur->right = cur->left;
            cur->left = nullptr;
        }
    }
};
