class Solution {
public:
    int pathSum(TreeNode* root, int targetSum) {
        int res = 0;
        unordered_map<long long, int> counts{{0, 1}};  // sums of the paths from the root to the ancestors
        vector<pair<TreeNode*, long long>> stack{{root, 0}};
        while (!stack.empty()) {
            auto [node, sum] = stack.back();
            stack.pop_back();
            if (!node) {  // marker: subtree of the node with this sum is done
                --counts[sum];
                continue;
            }
            sum += node->val;
            auto it = counts.find(sum - targetSum);
            if (it != counts.end()) res += it->second;
            ++counts[sum];
            stack.emplace_back(nullptr, sum);
            if (node->left) stack.emplace_back(node->left, sum);
            if (node->right) stack.emplace_back(node->right, sum);
        }
        return res;
    }
};
