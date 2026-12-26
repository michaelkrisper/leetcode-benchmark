typedef struct {
    int key;
    bool used;
} Slot;

// slot that holds key, or the empty slot where it belongs
static Slot* find(Slot* table, int bits, int key) {
    unsigned mask = (1u << bits) - 1;
    unsigned h = ((unsigned)key * 2654435769u) >> (32 - bits);
    while (table[h].used && table[h].key != key) h = (h + 1) & mask;
    return &table[h];
}

int longestConsecutive(int* nums, int numsSize) {
    int bits = 1;
    while ((1 << bits) < 2 * numsSize) bits++;
    Slot* table = calloc(1u << bits, sizeof(Slot));
    for (int i = 0; i < numsSize; i++) *find(table, bits, nums[i]) = (Slot){nums[i], true};
    int best = 0;
    for (int h = 0; h < 1 << bits; h++) {
        int x = table[h].key;
        if (!table[h].used || find(table, bits, x - 1)->used) continue;  // not the start of a run
        int end = x + 1;
        while (find(table, bits, end)->used) end++;
        if (end - x > best) best = end - x;
    }
    free(table);
    return best;
}
