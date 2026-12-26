typedef struct {
    int key;
    int count;  // 0 = empty slot
    int next;   // next slot with the same count, -1 = none
} Slot;

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* topKFrequent(int* nums, int numsSize, int k, int* returnSize) {
    int bits = 1;
    while ((1 << bits) < 2 * numsSize) bits++;
    unsigned mask = (1u << bits) - 1;
    Slot* table = calloc(mask + 1, sizeof(Slot));
    for (int i = 0; i < numsSize; i++) {
        unsigned h = ((unsigned)nums[i] * 2654435769u) >> (32 - bits);
        while (table[h].count && table[h].key != nums[i]) h = (h + 1) & mask;
        table[h].key = nums[i];
        table[h].count++;
    }
    int* buckets = malloc((numsSize + 1) * sizeof(int));  // first slot of every frequency
    for (int i = 0; i <= numsSize; i++) buckets[i] = -1;
    for (unsigned h = 0; h <= mask; h++) {
        if (table[h].count) {
            table[h].next = buckets[table[h].count];
            buckets[table[h].count] = h;
        }
    }
    int* res = malloc(k * sizeof(int));
    int n = 0;
    for (int count = numsSize; n < k; count--) {
        for (int h = buckets[count]; h >= 0 && n < k; h = table[h].next) res[n++] = table[h].key;
    }
    free(buckets);
    free(table);
    *returnSize = n;
    return res;
}
