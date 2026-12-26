typedef struct {
    int key;
    int count;  // 0 = empty slot
} Slot;

static Slot* find(Slot* table, int bits, int key) {
    unsigned h = ((unsigned)key * 2654435769u) >> (32 - bits);
    while (table[h].count && table[h].key != key) h = (h + 1) & ((1u << bits) - 1);
    return &table[h];
}

int subarraySum(int* nums, int numsSize, int k) {
    int bits = 1;
    while ((1 << bits) < 2 * (numsSize + 1)) bits++;
    Slot* counts = calloc(1u << bits, sizeof(Slot));  // how often each prefix sum occurred
    *find(counts, bits, 0) = (Slot){0, 1};
    int total = 0, res = 0;
    for (int i = 0; i < numsSize; i++) {
        total += nums[i];
        res += find(counts, bits, total - k)->count;
        Slot* slot = find(counts, bits, total);
        slot->key = total;
        slot->count++;
    }
    free(counts);
    return res;
}
