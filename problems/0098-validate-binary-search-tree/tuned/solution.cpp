// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root = lc::flat($)
class Solution {
public:
    bool isValidBST(span<const lc::FlatNode> tree) {
        static array<pair<int64_t, int64_t>, 10001> range;  // allowed values, exclusive; 0 = no node
        bool ok = true;
        range[1] = {INT64_MIN, INT64_MAX};
        for (size_t i = 1; i < tree.size(); ++i) {
            auto [val, left, right] = tree[i];
            auto [low, high] = range[i];
            ok &= (low < val) & (val < high);
            range[left] = {low, val};
            range[right] = {val, high};
        }
        return ok;
    }
};
