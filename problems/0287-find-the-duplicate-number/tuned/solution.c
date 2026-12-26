// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
int findDuplicate(int* nums, int numsSize) {
    uint64_t seen[100000 / 64 + 1] = {0};
    for (int i = 0;; i++) {
        uint64_t bit = 1ull << nums[i] % 64, *word = &seen[nums[i] / 64];
        if (*word & bit) return nums[i];
        *word |= bit;
    }
}
