int maxDepth(struct TreeNode* root) {
    // level by level: recursion could get 10^4 calls deep
    int cap = 64, head = 0, tail = 0;
    struct TreeNode** queue = malloc(cap * sizeof(struct TreeNode*));
    if (root) queue[tail++] = root;
    int depth = 0;
    while (head < tail) {
        depth++;
        for (int end = tail; head < end; head++) {
            struct TreeNode* node = queue[head];
            if (tail + 2 > cap) queue = realloc(queue, (cap *= 2) * sizeof(struct TreeNode*));
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
    }
    free(queue);
    return depth;
}
