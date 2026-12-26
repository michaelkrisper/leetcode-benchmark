// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root = lc::flat($)
class Solution {
public:
    int maxDepth(span<const lc::FlatNode> tree) {
        array<short, 10001> depth;  // 0 = no node
        int best = 0;
        depth[1] = 1;
        for (size_t i = 1; i < tree.size(); ++i) {
            int d = depth[i];
            best = max(best, d);
            depth[tree[i].left] = depth[tree[i].right] = d + 1;
        }
        return best;
    }
};
