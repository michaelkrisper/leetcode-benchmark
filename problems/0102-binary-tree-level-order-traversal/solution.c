/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** levelOrder(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    int cap = 64, head = 0, tail = 0;
    struct TreeNode** queue = malloc(cap * sizeof(struct TreeNode*));
    int levels = 0, levelCap = 16;
    int** res = malloc(levelCap * sizeof(int*));
    int* sizes = malloc(levelCap * sizeof(int));
    if (root) queue[tail++] = root;
    while (head < tail) {
        int size = tail - head;
        int* level = malloc(size * sizeof(int));
        for (int i = 0; i < size; i++) {
            struct TreeNode* node = queue[head++];
            level[i] = node->val;
            if (tail + 2 > cap) queue = realloc(queue, (cap *= 2) * sizeof(struct TreeNode*));
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        if (levels == levelCap) {
            levelCap *= 2;
            res = realloc(res, levelCap * sizeof(int*));
            sizes = realloc(sizes, levelCap * sizeof(int));
        }
        res[levels] = level;
        sizes[levels++] = size;
    }
    free(queue);
    *returnSize = levels;
    *returnColumnSizes = sizes;
    return res;
}
