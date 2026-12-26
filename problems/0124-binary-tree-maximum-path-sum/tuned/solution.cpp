// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root = lc::flat($)
class Solution {
public:
    int maxPathSum(span<const lc::FlatNode> tree) {
        static array<int, 30001> gain;  // best path down from the node, at least 0; gain[0] = 0: no node
        int best = INT_MIN;
        for (size_t i = tree.size() - 1; i > 0; --i) {
            int left = gain[tree[i].left], right = gain[tree[i].right], val = tree[i].val;
            gain[i] = max(0, val + max(left, right));
            best = max(best, val + left + right);
        }
        return best;
    }
};
