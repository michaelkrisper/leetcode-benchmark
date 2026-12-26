enum { MAX_NODES = 1000, MAP_BITS = 12 };

typedef struct {
    long long sum;
    int count;
    bool used;
} Slot;

typedef struct {
    struct TreeNode* node;
    long long sum;
} Entry;

// Counter for a sum; looking one up creates it, so there are at most 2 * MAX_NODES + 1 of them.
static int* counter(Slot* map, long long sum) {
    unsigned h = ((unsigned long long)sum * 0x9E3779B97F4A7C15ull) >> (64 - MAP_BITS);
    while (map[h].used && map[h].sum != sum) h = (h + 1) & ((1 << MAP_BITS) - 1);
    map[h].used = true;
    map[h].sum = sum;
    return &map[h].count;
}

int pathSum(struct TreeNode* root, int targetSum) {
    int res = 0;
    Slot* counts = calloc(1 << MAP_BITS, sizeof(Slot));  // sums of the paths from the root to the ancestors
    *counter(counts, 0) = 1;
    Entry stack[2 * MAX_NODES + 1];
    int top = 0;
    stack[top++] = (Entry){root, 0};
    while (top > 0) {
        struct TreeNode* node = stack[--top].node;
        long long sum = stack[top].sum;
        if (!node) {  // marker: subtree of the node with this sum is done
            --*counter(counts, sum);
            continue;
        }
        sum += node->val;
        res += *counter(counts, sum - targetSum);
        ++*counter(counts, sum);
        stack[top++] = (Entry){NULL, sum};
        if (node->left) stack[top++] = (Entry){node->left, sum};
        if (node->right) stack[top++] = (Entry){node->right, sum};
    }
    free(counts);
    return res;
}
