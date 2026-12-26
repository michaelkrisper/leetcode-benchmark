/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* rightSideView(struct TreeNode* root, int* returnSize) {
    *returnSize = 0;
    if (!root) return NULL;
    int cap = 64, head = 0, tail = 0;
    struct TreeNode** queue = malloc(cap * sizeof(struct TreeNode*));
    int* res = malloc(cap * sizeof(int));
    queue[tail++] = root;
    while (head < tail) {
        for (int end = tail; head < end; head++) {
            if (tail + 2 > cap) {
                cap *= 2;
                queue = realloc(queue, cap * sizeof(struct TreeNode*));
                res = realloc(res, cap * sizeof(int));
            }
            struct TreeNode* node = queue[head];
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        res[(*returnSize)++] = queue[head - 1]->val;
    }
    free(queue);
    return res;
}
