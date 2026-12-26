int kthSmallest(struct TreeNode* root, int k) {
    int cap = 64, top = 0;
    struct TreeNode** stack = malloc(cap * sizeof(struct TreeNode*));
    struct TreeNode* node = root;
    for (;;) {
        for (; node; node = node->left) {
            if (top == cap) {
                cap *= 2;
                stack = realloc(stack, cap * sizeof(struct TreeNode*));
            }
            stack[top++] = node;
        }
        node = stack[--top];
        if (--k == 0) break;
        node = node->right;
    }
    free(stack);
    return node->val;
}
