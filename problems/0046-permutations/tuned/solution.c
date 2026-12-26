// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @out Rows = toLists($)
typedef struct {
    uint64_t* rows;  // eight int8_t each, the first len count
    int size, len;
} Rows;

Rows permute(int* nums, int numsSize) {
    int total = 1;
    for (int k = 2; k <= numsSize; k++) total *= k;
    Rows res = {malloc(total * sizeof(uint64_t)), 1, numsSize};
    uint64_t* rows = res.rows;
    rows[0] = 0;
    for (int k = 0; k < numsSize; k++) {
        for (int at = k; at >= 0; at--) {  // position of the new number
            uint64_t before = (1ull << 8 * at) - 1, num = (uint64_t)(uint8_t)nums[k] << 8 * at;
            for (int i = 0; i < res.size; i++) {
                rows[at * res.size + i] = (rows[i] & before) | (rows[i] & ~before) << 8 | num;
            }
        }
        res.size *= k + 1;
    }
    return res;
}

static int** toLists(Rows r, int* size, int** cols) {
    int** lists = malloc(r.size * sizeof(int*));
    *cols = malloc(r.size * sizeof(int));
    for (int i = 0; i < r.size; i++) {
        lists[i] = malloc(r.len * sizeof(int));
        for (int k = 0; k < r.len; k++) lists[i][k] = ((int8_t*)&r.rows[i])[k];
        (*cols)[i] = r.len;
    }
    *size = r.size;
    return lists;
}
