class Solution {
    struct Entry {
        TreeNode* node;
        int parent;
        int height;
    };

public:
    int diameterOfBinaryTree(TreeNode* root) {
        // level order; backwards, children come before their parents
        vector<Entry> nodes{{root, -1, 0}};
        for (int i = 0; i < (int)nodes.size(); ++i) {
            TreeNode* node = nodes[i].node;
            if (node->left) nodes.push_back({node->left, i, 0});
            if (node->right) nodes.push_back({node->right, i, 0});
        }
        int best = 0;
        for (int i = (int)nodes.size() - 1; i > 0; --i) {
            Entry& p = nodes[nodes[i].parent];
            int arm = nodes[i].height + 1;
            best = max(best, p.height + arm);
            p.height = max(p.height, arm);
        }
        return best;
    }
};
