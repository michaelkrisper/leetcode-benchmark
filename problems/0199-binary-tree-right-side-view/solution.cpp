class Solution {
public:
    vector<int> rightSideView(TreeNode* root) {
        vector<int> res;
        vector<TreeNode*> level, next;
        if (root) level.push_back(root);
        while (!level.empty()) {
            res.push_back(level.back()->val);
            next.clear();
            for (TreeNode* node : level) {
                if (node->left) next.push_back(node->left);
                if (node->right) next.push_back(node->right);
            }
            swap(level, next);
        }
        return res;
    }
};
