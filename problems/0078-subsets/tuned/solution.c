// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @out Subsets = toLists($)
typedef struct {
    int8_t size, vals[15];
} Subset;

typedef struct {
    Subset* at;
    int size;
} Subsets;

Subsets subsets(int* nums, int numsSize) {
    Subsets res = {malloc(sizeof(Subset) << numsSize), 1};
    res.at[0].size = 0;
    for (int i = 0; i < numsSize; i++, res.size *= 2) {
        Subset* with = memcpy(res.at + res.size, res.at, res.size * sizeof(Subset));
        for (int k = 0; k < res.size; k++) with[k].vals[with[k].size++] = nums[i];
    }
    return res;
}

static int** toLists(Subsets s, int* size, int** cols) {
    int** lists = malloc(s.size * sizeof(int*));
    *cols = malloc(s.size * sizeof(int));
    for (int i = 0; i < s.size; i++) {
        int n = (*cols)[i] = s.at[i].size;
        lists[i] = malloc((n + 1) * sizeof(int));
        for (int k = 0; k < n; k++) lists[i][k] = s.at[i].vals[k];
    }
    *size = s.size;
    return lists;
}
