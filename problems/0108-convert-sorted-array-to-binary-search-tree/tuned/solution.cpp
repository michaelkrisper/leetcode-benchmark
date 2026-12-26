// @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
// @out = lc::tree($)
class Solution {
public:
    vector<lc::FlatNode> sortedArrayToBST(span<const int> nums) {
        static array<pair<short, short>, 10001> part;  // first number and size of the subtree; 0 = no node
        vector<lc::FlatNode> tree(nums.size() + 1);
        part[1] = {0, nums.size()};
        for (size_t i = 1; i < tree.size(); ++i) {
            auto [from, size] = part[i];
            int smaller = size / 2, larger = size - 1 - smaller;
            unsigned short left = smaller ? i + 1 : 0, right = larger ? i + 1 + smaller : 0;
            tree[i] = {nums[from + smaller], left, right};
            part[left] = {from, smaller};
            part[right] = {from + smaller + 1, larger};
        }
        return tree;
    }
};
