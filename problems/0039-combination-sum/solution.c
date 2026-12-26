typedef struct {
    int** rows;
    int* sizes;
    int count, cap;
} Result;

static int cmpInt(const void* a, const void* b) {
    int x = *(const int*)a, y = *(const int*)b;
    return (x > y) - (x < y);
}

static void extend(const int* candidates, int n, int left, int* path, int depth, Result* res) {
    if (left == 0) {
        if (res->count == res->cap) {
            res->cap *= 2;
            res->rows = realloc(res->rows, res->cap * sizeof(int*));
            res->sizes = realloc(res->sizes, res->cap * sizeof(int));
        }
        int* row = malloc(depth * sizeof(int));
        memcpy(row, path, depth * sizeof(int));
        res->rows[res->count] = row;
        res->sizes[res->count++] = depth;
        return;
    }
    for (int i = 0; i < n && candidates[i] <= left; i++) {
        path[depth] = candidates[i];
        extend(candidates + i, n - i, left - candidates[i], path, depth + 1, res);
    }
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** combinationSum(int* candidates, int candidatesSize, int target, int* returnSize, int** returnColumnSizes) {
    qsort(candidates, candidatesSize, sizeof(int), cmpInt);
    Result res = {malloc(16 * sizeof(int*)), malloc(16 * sizeof(int)), 0, 16};
    int path[target];  // candidates are >= 2, so this is more than enough
    extend(candidates, candidatesSize, target, path, 0, &res);
    *returnSize = res.count;
    *returnColumnSizes = res.sizes;
    return res.rows;
}
