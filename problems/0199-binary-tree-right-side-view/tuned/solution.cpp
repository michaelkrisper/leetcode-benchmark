// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root = lc::flat($)
class Solution {
public:
    vector<int> rightSideView(span<const lc::FlatNode> tree) {
        array<unsigned char, 101> depth;  // 0 = no node
        array<int, 101> view;
        int levels = 0;
        depth[1] = 0;
        for (size_t i = 1; i < tree.size(); ++i) {
            int d = depth[i];
            view[d] = tree[i].val;
            levels = max(levels, d + 1);
            depth[tree[i].left] = depth[tree[i].right] = d + 1;
        }
        return vector<int>(view.begin(), view.begin() + levels);
    }
};
