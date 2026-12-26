typedef struct {
    struct TreeNode* node;
    bool done;
} Frame;

static int max(int a, int b) {
    return a > b ? a : b;
}

int maxPathSum(struct TreeNode* root) {
    int best = root->val;
    int cap = 64, top = 0, count = 0;
    Frame* stack = malloc(cap * sizeof(Frame));
    int* gains = malloc(cap * sizeof(int));  // best downward path sum (at least 0) of every finished subtree
    stack[top++] = (Frame){root, false};
    while (top > 0) {
        if (top + 2 > cap) {
            cap *= 2;
            stack = realloc(stack, cap * sizeof(Frame));
            gains = realloc(gains, cap * sizeof(int));
        }
        Frame f = stack[--top];
        if (!f.node) {
            gains[count++] = 0;
        } else if (!f.done) {
            stack[top++] = (Frame){f.node, true};
            stack[top++] = (Frame){f.node->right, false};
            stack[top++] = (Frame){f.node->left, false};
        } else {
            int right = gains[--count];
            int left = gains[--count];
            best = max(best, f.node->val + left + right);
            gains[count++] = max(0, f.node->val + max(left, right));
        }
    }
    free(stack);
    free(gains);
    return best;
}
