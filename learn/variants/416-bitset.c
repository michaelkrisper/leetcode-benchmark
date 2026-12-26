bool canPartition(int* nums, int numsSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    if (total % 2) return false;
    int half = total / 2;
    int words = half / 64 + 1;
    uint64_t* possible = calloc(words, sizeof(uint64_t));  // bit s: s is a sum of a subset
    possible[0] = 1;
    for (int i = 0; i < numsSize; i++) {
        int skip = nums[i] / 64, shift = nums[i] % 64;
        for (int w = words - 1; w >= skip; w--) {
            uint64_t moved = possible[w - skip] << shift;
            if (shift && w > skip) moved |= possible[w - skip - 1] >> (64 - shift);
            possible[w] |= moved;
        }
    }
    bool res = possible[half / 64] >> half % 64 & 1;
    free(possible);
    return res;
}
