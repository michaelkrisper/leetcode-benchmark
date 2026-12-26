class Solution {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        // Depth-first with an explicit path. Once the first node is found, res is its deepest
        // ancestor that is still on the path; the second node must be below it.
        vector<pair<TreeNode*, int>> path{{root, 0}};  // node, children already visited
        TreeNode* res = nullptr;
        while (!path.empty()) {
            auto& [node, step] = path.back();
            if (step == 0 && (node == p || node == q)) {
                if (res) return res;
                res = node;
            }
            if (step == 2) {
                bool done = node == res;
                path.pop_back();
                if (done) res = path.empty() ? nullptr : path.back().first;
                continue;
            }
            TreeNode* child = step++ ? node->right : node->left;
            if (child) path.emplace_back(child, 0);
        }
        return res;
    }
};
