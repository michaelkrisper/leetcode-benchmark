/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* inorderTraversal(struct TreeNode* root, int* returnSize) {
    int cap = 16, depth = 0, resCap = 16;
    struct TreeNode** stack = malloc(cap * sizeof(struct TreeNode*));
    int* res = malloc(resCap * sizeof(int));
    *returnSize = 0;
    struct TreeNode* cur = root;
    while (cur || depth > 0) {
        while (cur) {
            if (depth == cap) stack = realloc(stack, (cap *= 2) * sizeof(struct TreeNode*));
            stack[depth++] = cur;
            cur = cur->left;
        }
        cur = stack[--depth];
        if (*returnSize == resCap) res = realloc(res, (resCap *= 2) * sizeof(int));
        res[(*returnSize)++] = cur->val;
        cur = cur->right;
    }
    free(stack);
    return res;
}
