class Solution {
public:
    vector<vector<int>> levelOrder(TreeNode* root) {
        vector<vector<int>> res;
        queue<TreeNode*> queue;
        if (root) queue.push(root);
        while (!queue.empty()) {
            vector<int> level(queue.size());
            for (int& val : level) {
                TreeNode* node = queue.front();
                queue.pop();
                val = node->val;
                if (node->left) queue.push(node->left);
                if (node->right) queue.push(node->right);
            }
            res.push_back(std::move(level));
        }
        return res;
    }
};
