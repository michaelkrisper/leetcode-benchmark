typedef struct {
    int key;
    int idx;  // index + 1; 0 = empty slot
} Slot;

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    int bits = 1;
    while ((1 << bits) < 2 * numsSize) bits++;
    unsigned mask = (1u << bits) - 1;
    Slot* table = calloc(mask + 1, sizeof(Slot));
    int* res = malloc(2 * sizeof(int));
    *returnSize = 0;
    for (int i = 0; i < numsSize; i++) {
        int need = target - nums[i];
        for (unsigned h = ((unsigned)need * 2654435769u) >> (32 - bits); table[h].idx; h = (h + 1) & mask) {
            if (table[h].key == need) {
                res[0] = table[h].idx - 1;
                res[1] = i;
                *returnSize = 2;
                free(table);
                return res;
            }
        }
        unsigned h = ((unsigned)nums[i] * 2654435769u) >> (32 - bits);
        while (table[h].idx && table[h].key != nums[i]) h = (h + 1) & mask;
        table[h].key = nums[i];
        table[h].idx = i + 1;
    }
    free(table);
    return res;
}
