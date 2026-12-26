// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root FlatTree = lc_flat($)
int diameterOfBinaryTree(FlatTree tree) {
    static short height[10001];  // height[0] = 0: no node
    int best = 0;
    for (int i = tree.size; i > 0; i--) {
        int left = height[tree.at[i].left], right = height[tree.at[i].right];
        height[i] = (left > right ? left : right) + 1;
        best = left + right > best ? left + right : best;
    }
    return best;
}
