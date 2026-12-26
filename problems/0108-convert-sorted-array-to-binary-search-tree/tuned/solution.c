// @algo Builds the tree as one array with indices in preorder instead of single nodes; every node hands its range to its children, no recursion
// @out FlatTree = lc_tree($)
FlatTree sortedArrayToBST(int* nums, int numsSize) {
    static struct { short from, size; } part[10002];  // numbers of the subtree; 0 = no node
    FlatTree tree = {malloc((numsSize + 1) * sizeof(FlatNode)), numsSize};
    part[1].from = 0;
    part[1].size = numsSize;
    for (int i = 1; i <= numsSize; i++) {
        int from = part[i].from, smaller = part[i].size / 2, larger = part[i].size - 1 - smaller;
        int left = smaller ? i + 1 : 0, right = larger ? i + 1 + smaller : 0;
        tree.at[i] = (FlatNode){nums[from + smaller], left, right};
        part[left].from = from;
        part[left].size = smaller;
        part[right].from = from + smaller + 1;
        part[right].size = larger;
    }
    return tree;
}
