bool isValidBST(struct TreeNode* root) {
    // in-order values must increase; iterative because the tree can be 10^4 levels deep
    long long prev = LLONG_MIN;
    int cap = 64, depth = 0;
    struct TreeNode** stack = malloc(cap * sizeof(struct TreeNode*));
    struct TreeNode* cur = root;
    bool ok = true;
    while (ok && (cur || depth > 0)) {
        while (cur) {
            if (depth == cap) stack = realloc(stack, (cap *= 2) * sizeof(struct TreeNode*));
            stack[depth++] = cur;
            cur = cur->left;
        }
        cur = stack[--depth];
        ok = cur->val > prev;
        prev = cur->val;
        cur = cur->right;
    }
    free(stack);
    return ok;
}
