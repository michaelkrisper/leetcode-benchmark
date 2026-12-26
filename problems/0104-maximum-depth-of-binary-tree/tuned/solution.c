// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root FlatTree = lc_flat($)
int maxDepth(FlatTree tree) {
    static short depth[10001];  // 0 = no node
    int best = 0;
    depth[1] = 1;
    for (int i = 1; i <= tree.size; i++) {
        int d = depth[i];
        best = d > best ? d : best;
        depth[tree.at[i].left] = depth[tree.at[i].right] = d + 1;
    }
    return best;
}
