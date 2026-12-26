static int cmpInt(const void* a, const void* b) {
    int x = *(const int*)a, y = *(const int*)b;
    return (x > y) - (x < y);
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** threeSum(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int cap = 64, count = 0;
    int** res = malloc(cap * sizeof(int*));
    for (int i = 0; i < numsSize - 2 && nums[i] <= 0; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;
        int lo = i + 1, hi = numsSize - 1;
        while (lo < hi) {
            int sum = nums[i] + nums[lo] + nums[hi];
            if (sum < 0) {
                lo++;
            } else if (sum > 0) {
                hi--;
            } else {
                if (count == cap) {
                    cap *= 2;
                    res = realloc(res, cap * sizeof(int*));
                }
                int* t = malloc(3 * sizeof(int));
                t[0] = nums[i];
                t[1] = nums[lo++];
                t[2] = nums[hi--];
                res[count++] = t;
                while (lo < hi && nums[lo] == nums[lo - 1]) lo++;
            }
        }
    }
    *returnSize = count;
    *returnColumnSizes = malloc(count * sizeof(int));
    for (int i = 0; i < count; i++) (*returnColumnSizes)[i] = 3;
    return res;
}
