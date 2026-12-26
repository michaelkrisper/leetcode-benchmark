// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root FlatTree = lc_flat($)
int* inorderTraversal(FlatTree tree, int* returnSize) {
    int size[101] = {0}, start[101] = {0};  // nodes in the subtree, position of its first value; 0 = no node
    int* res = malloc((tree.size + 1) * sizeof(int));
    for (int i = tree.size; i > 0; i--) size[i] = size[tree.at[i].left] + size[tree.at[i].right] + 1;
    for (int i = 1; i <= tree.size; i++) {
        FlatNode node = tree.at[i];
        int first = start[i], at = first + size[node.left];
        res[at] = node.val;
        start[node.left] = first;
        start[node.right] = at + 1;
    }
    *returnSize = tree.size;
    return res;
}
