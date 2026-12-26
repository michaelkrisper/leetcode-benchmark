// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root FlatTree = lc_flat($)
int maxPathSum(FlatTree tree) {
    static int gain[30001];  // best path down from the node, at least 0; gain[0] = 0: no node
    int best = INT_MIN;
    for (int i = tree.size; i > 0; i--) {
        int left = gain[tree.at[i].left], right = gain[tree.at[i].right], val = tree.at[i].val;
        int down = val + (left > right ? left : right), across = val + left + right;
        gain[i] = down > 0 ? down : 0;
        best = across > best ? across : best;
    }
    return best;
}
