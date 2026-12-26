// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root FlatTree = lc_flat($)
int kthSmallest(FlatTree tree, int k) {
    static short size[10001];  // nodes in the subtree; size[0] = 0: no node
    for (int i = tree.size; i > 0; i--) size[i] = size[tree.at[i].left] + size[tree.at[i].right] + 1;
    for (int i = 1;;) {
        int smaller = size[tree.at[i].left];
        if (k == smaller + 1) return tree.at[i].val;
        i = k <= smaller ? tree.at[i].left : tree.at[i].right;
        if (k > smaller) k -= smaller + 1;
    }
}
