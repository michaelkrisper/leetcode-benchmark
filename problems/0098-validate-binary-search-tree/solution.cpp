class Solution {
public:
    bool isValidBST(TreeNode* root) {
        // in-order values must increase; iterative because the tree can be 10^4 levels deep
        long long prev = LLONG_MIN;
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            if (cur->val <= prev) return false;
            prev = cur->val;
            cur = cur->right;
        }
        return true;
    }
};
