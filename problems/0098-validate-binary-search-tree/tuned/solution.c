// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root FlatTree = lc_flat($)
bool isValidBST(FlatTree tree) {
    static struct { int64_t low, high; } range[10001];  // allowed values, exclusive; 0 = no node
    bool ok = true;
    range[1].low = INT64_MIN;
    range[1].high = INT64_MAX;
    for (int i = 1; i <= tree.size; i++) {
        FlatNode node = tree.at[i];
        int64_t low = range[i].low, high = range[i].high;
        ok &= (low < node.val) & (node.val < high);
        range[node.left].low = low;
        range[node.left].high = node.val;
        range[node.right].low = node.val;
        range[node.right].high = high;
    }
    return ok;
}
