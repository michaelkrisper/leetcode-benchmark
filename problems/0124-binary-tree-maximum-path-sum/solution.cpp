class Solution {
public:
    int maxPathSum(TreeNode* root) {
        int best = root->val;
        vector<int> gains;  // best downward path sum (at least 0) of every finished subtree
        vector<pair<TreeNode*, bool>> stack{{root, false}};
        while (!stack.empty()) {
            auto [node, done] = stack.back();
            stack.pop_back();
            if (!node) {
                gains.push_back(0);
            } else if (!done) {
                stack.emplace_back(node, true);
                stack.emplace_back(node->right, false);
                stack.emplace_back(node->left, false);
            } else {
                int right = gains.back();
                gains.pop_back();
                int left = gains.back();
                gains.pop_back();
                best = max(best, node->val + left + right);
                gains.push_back(max(0, node->val + max(left, right)));
            }
        }
        return best;
    }
};
