static void swap(int* a, int* b) {
    int t = *a;
    *a = *b;
    *b = t;
}

static void place(int* nums, int n, int pos, int** res, int* count) {
    if (pos == n) {
        int* row = malloc(n * sizeof(int));
        memcpy(row, nums, n * sizeof(int));
        res[(*count)++] = row;
        return;
    }
    for (int i = pos; i < n; i++) {
        swap(&nums[pos], &nums[i]);
        place(nums, n, pos + 1, res, count);
        swap(&nums[pos], &nums[i]);
    }
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** permute(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    int total = 1;
    for (int i = 2; i <= numsSize; i++) total *= i;
    int** res = malloc(total * sizeof(int*));
    *returnSize = 0;
    place(nums, numsSize, 0, res, returnSize);
    *returnColumnSizes = malloc(total * sizeof(int));
    for (int i = 0; i < total; i++) (*returnColumnSizes)[i] = numsSize;
    return res;
}
