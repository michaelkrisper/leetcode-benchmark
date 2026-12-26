// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root = lc::flat($)
class Solution {
public:
    vector<int> inorderTraversal(span<const lc::FlatNode> tree) {
        array<int, 101> size, start;  // nodes in the subtree, position of its first value; 0 = no node
        size[0] = start[1] = 0;
        vector<int> res(tree.size() - 1);
        for (size_t i = tree.size() - 1; i > 0; --i) size[i] = size[tree[i].left] + size[tree[i].right] + 1;
        for (size_t i = 1; i < tree.size(); ++i) {
            int first = start[i], at = first + size[tree[i].left];
            res[at] = tree[i].val;
            start[tree[i].left] = first;
            start[tree[i].right] = at + 1;
        }
        return res;
    }
};
