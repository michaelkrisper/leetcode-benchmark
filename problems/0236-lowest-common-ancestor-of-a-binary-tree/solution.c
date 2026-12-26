typedef struct {
    struct TreeNode* node;
    int step;  // children already visited
} Entry;

struct TreeNode* lowestCommonAncestor(struct TreeNode* root, struct TreeNode* p, struct TreeNode* q) {
    // Depth-first with an explicit path. Once the first node is found, res is its deepest
    // ancestor that is still on the path; the second node must be below it.
    int cap = 64, depth = 0;
    Entry* path = malloc(cap * sizeof(Entry));
    path[depth++] = (Entry){root, 0};
    struct TreeNode* res = NULL;
    while (depth) {
        Entry* top = &path[depth - 1];
        struct TreeNode* node = top->node;
        if (top->step == 0 && (node == p || node == q)) {
            if (res) break;
            res = node;
        }
        if (top->step == 2) {
            depth--;
            if (node == res) res = depth ? path[depth - 1].node : NULL;
            continue;
        }
        struct TreeNode* child = top->step++ ? node->right : node->left;
        if (child) {
            if (depth == cap) {
                cap *= 2;
                path = realloc(path, cap * sizeof(Entry));
            }
            path[depth++] = (Entry){child, 0};
        }
    }
    free(path);
    return res;
}
