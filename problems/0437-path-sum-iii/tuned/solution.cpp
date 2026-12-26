// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root = lc::flat($)
class Solution {
public:
    int pathSum(span<const lc::FlatNode> tree, int targetSum) {
        array<short, 1001> depth;   // 0 = no node
        array<int64_t, 1001> sums;  // sums[d]: sum of the first d nodes on the path to the current one
        int res = 0;
        depth[1] = 0;
        sums[0] = 0;
        for (size_t i = 1; i < tree.size(); ++i) {
            auto [val, left, right] = tree[i];
            int d = depth[i];
            int64_t sum = sums[d] + val;
            res += count(sums.begin(), sums.begin() + d + 1, sum - targetSum);
            sums[d + 1] = sum;
            depth[left] = depth[right] = d + 1;
        }
        return res;
    }
};
