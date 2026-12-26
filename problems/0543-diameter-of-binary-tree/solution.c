typedef struct {
    struct TreeNode* node;
    int parent;
    int height;
} Entry;

int diameterOfBinaryTree(struct TreeNode* root) {
    // level order; backwards, children come before their parents
    int cap = 64, n = 0;
    Entry* nodes = malloc(cap * sizeof(Entry));
    nodes[n++] = (Entry){root, -1, 0};
    for (int i = 0; i < n; i++) {
        if (n + 2 > cap) {
            cap *= 2;
            nodes = realloc(nodes, cap * sizeof(Entry));
        }
        struct TreeNode* node = nodes[i].node;
        if (node->left) nodes[n++] = (Entry){node->left, i, 0};
        if (node->right) nodes[n++] = (Entry){node->right, i, 0};
    }
    int best = 0;
    for (int i = n - 1; i > 0; i--) {
        Entry* p = &nodes[nodes[i].parent];
        int arm = nodes[i].height + 1;
        if (p->height + arm > best) best = p->height + arm;
        if (arm > p->height) p->height = arm;
    }
    free(nodes);
    return best;
}
