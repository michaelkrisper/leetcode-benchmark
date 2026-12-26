// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root FlatTree = lc_flat($)
// @out Levels = toLists($)
typedef struct {
    int* vals;  // all levels one after the other
    int* ends;  // end of each level, same memory block
    int size;
} Levels;

Levels levelOrder(FlatTree tree) {
    unsigned short depth[2001];  // 0 = no node
    int start[2002] = {0};
    Levels res = {malloc((2 * tree.size + 1) * sizeof(int))};
    res.ends = res.vals + tree.size;
    depth[1] = 0;
    for (int i = 1; i <= tree.size; i++) {
        int d = depth[i];
        start[d + 1]++;
        res.size = d + 1 > res.size ? d + 1 : res.size;
        depth[tree.at[i].left] = depth[tree.at[i].right] = d + 1;
    }
    for (int d = 0; d < res.size; d++) res.ends[d] = start[d + 1] += start[d];
    for (int i = 1; i <= tree.size; i++) res.vals[start[depth[i]]++] = tree.at[i].val;
    return res;
}

static int** toLists(Levels l, int* size, int** cols) {
    int** lists = malloc((l.size + 1) * sizeof(int*));
    *cols = malloc((l.size + 1) * sizeof(int));
    for (int i = 0, start = 0; i < l.size; start = l.ends[i++]) {
        int n = (*cols)[i] = l.ends[i] - start;
        lists[i] = memcpy(malloc(n * sizeof(int)), l.vals + start, n * sizeof(int));
    }
    *size = l.size;
    return lists;
}
