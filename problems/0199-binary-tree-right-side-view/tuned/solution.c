// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root FlatTree = lc_flat($)
int* rightSideView(FlatTree tree, int* returnSize) {
    unsigned char depth[101];  // 0 = no node
    int* view = malloc((tree.size + 1) * sizeof(int));
    int levels = 0;
    depth[1] = 0;
    for (int i = 1; i <= tree.size; i++) {
        int d = depth[i];
        view[d] = tree.at[i].val;
        levels = d + 1 > levels ? d + 1 : levels;
        depth[tree.at[i].left] = depth[tree.at[i].right] = d + 1;
    }
    *returnSize = levels;
    return view;
}
