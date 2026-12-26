class Solution {
public:
    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        vector<TreeNode*> stack{root};  // nodes whose right subtree is still open
        size_t j = 0;
        for (size_t i = 1; i < preorder.size(); ++i) {
            TreeNode* node = new TreeNode(preorder[i]);
            TreeNode* parent = stack.back();
            if (parent->val != inorder[j]) {
                parent->left = node;
            } else {
                while (!stack.empty() && stack.back()->val == inorder[j]) {
                    parent = stack.back();
                    stack.pop_back();
                    ++j;
                }
                parent->right = node;
            }
            stack.push_back(node);
        }
        return root;
    }
};
