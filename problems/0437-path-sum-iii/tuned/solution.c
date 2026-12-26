// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root FlatTree = lc_flat($)
int pathSum(FlatTree tree, int targetSum) {
    short depth[1001];     // 0 = no node
    int64_t sums[1001];    // sums[d]: sum of the first d nodes on the path to the current one
    int res = 0;
    depth[1] = 0;
    sums[0] = 0;
    for (int i = 1; i <= tree.size; i++) {
        FlatNode node = tree.at[i];
        int d = depth[i], hits = 0;
        int64_t sum = sums[d] + node.val, start = sum - targetSum;
        for (int k = 0; k <= d; k++) hits += sums[k] == start;
        res += hits;
        sums[d + 1] = sum;
        depth[node.left] = depth[node.right] = d + 1;
    }
    return res;
}
