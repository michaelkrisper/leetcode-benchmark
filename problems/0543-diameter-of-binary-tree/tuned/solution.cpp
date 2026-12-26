// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root = lc::flat($)
class Solution {
public:
    int diameterOfBinaryTree(span<const lc::FlatNode> tree) {
        static array<short, 10001> height;  // height[0] = 0: no node
        int best = 0;
        for (size_t i = tree.size() - 1; i > 0; --i) {
            int left = height[tree[i].left], right = height[tree[i].right];
            height[i] = max(left, right) + 1;
            best = max(best, left + right);
        }
        return best;
    }
};
