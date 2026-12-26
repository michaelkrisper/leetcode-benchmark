static struct TreeNode* newNode(int val) {
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = val;
    node->left = node->right = NULL;
    return node;
}

struct TreeNode* buildTree(int* preorder, int preorderSize, int* inorder, int inorderSize) {
    struct TreeNode** stack = malloc(preorderSize * sizeof(struct TreeNode*));  // nodes whose right subtree is still open
    struct TreeNode* root = newNode(preorder[0]);
    int top = 0, j = 0;
    stack[top++] = root;
    for (int i = 1; i < preorderSize; i++) {
        struct TreeNode* node = newNode(preorder[i]);
        struct TreeNode* parent = stack[top - 1];
        if (parent->val != inorder[j]) {
            parent->left = node;
        } else {
            while (top > 0 && stack[top - 1]->val == inorder[j]) {
                parent = stack[--top];
                j++;
            }
            parent->right = node;
        }
        stack[top++] = node;
    }
    free(stack);
    return root;
}
