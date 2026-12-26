// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root = lc::flat($)
class Solution {
public:
    int kthSmallest(span<const lc::FlatNode> tree, int k) {
        static array<short, 10001> size;  // nodes in the subtree; size[0] = 0: no node
        for (size_t i = tree.size() - 1; i > 0; --i) size[i] = size[tree[i].left] + size[tree[i].right] + 1;
        for (int i = 1;;) {
            int smaller = size[tree[i].left];
            if (k == smaller + 1) return tree[i].val;
            i = k <= smaller ? tree[i].left : tree[i].right;
            if (k > smaller) k -= smaller + 1;
        }
    }
};
