// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @out FlatTree = lc_tree($)
FlatTree buildTree(int* preorder, int preorderSize, int* inorder, int inorderSize) {
    // The preorder walk goes down to the left until it reaches the next value of the inorder walk.
    static int stack[3001];  // nodes without a right child yet
    int n = preorderSize, top = 0, j = 0;
    FlatTree tree = {malloc((n + 1) * sizeof(FlatNode)), n};
    tree.at[0] = (FlatNode){INT_MIN, 0, 0};
    stack[0] = 0;
    for (int i = 1; i <= n; i++) {
        tree.at[i] = (FlatNode){preorder[i - 1], 0, 0};
        int parent = 0;
        while (tree.at[stack[top]].val == inorder[j]) {
            parent = stack[top--];
            j++;
        }
        if (parent) tree.at[parent].right = i;
        else tree.at[stack[top]].left = i;
        stack[++top] = i;
    }
    tree.at[0].left = 0;
    return tree;
}
