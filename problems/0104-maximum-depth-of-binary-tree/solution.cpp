class Solution {
public:
    int maxDepth(TreeNode* root) {
        // level by level: recursion could get 10^4 calls deep
        int depth = 0;
        vector<TreeNode*> level, next;
        if (root) level.push_back(root);
        while (!level.empty()) {
            ++depth;
            next.clear();
            for (TreeNode* node : level) {
                if (node->left) next.push_back(node->left);
                if (node->right) next.push_back(node->right);
            }
            swap(level, next);
        }
        return depth;
    }
};
