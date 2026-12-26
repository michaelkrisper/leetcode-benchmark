typedef struct {
    int** rows;
    int* sizes;
    int count;
} Result;

static void extend(const int* nums, int n, int* path, int depth, Result* res) {
    int* row = malloc(depth * sizeof(int));
    memcpy(row, path, depth * sizeof(int));
    res->rows[res->count] = row;
    res->sizes[res->count++] = depth;
    for (int i = 0; i < n; i++) {
        path[depth] = nums[i];
        extend(nums + i + 1, n - i - 1, path, depth + 1, res);
    }
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** subsets(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    int total = 1 << numsSize;
    Result res = {malloc(total * sizeof(int*)), malloc(total * sizeof(int)), 0};
    int path[numsSize];
    extend(nums, numsSize, path, 0, &res);
    *returnSize = res.count;
    *returnColumnSizes = res.sizes;
    return res.rows;
}
