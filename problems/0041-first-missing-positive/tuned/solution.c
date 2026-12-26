// @algo Ticks off existing numbers in a bit set (12 KB, fits into the L1 cache) instead of moving them around; the first free bit is the answer
int firstMissingPositive(int* nums, int numsSize) {
    uint64_t seen[100000 / 64 + 2] = {0};
    for (int i = 0; i < numsSize; i++) {
        unsigned x = nums[i] - 1u;
        x = x < (unsigned)numsSize ? x : numsSize + 1u;  // too large, zero and negative: the bit after the possible answers
        seen[x / 64] |= 1ull << x % 64;
    }
    for (int w = 0;; w++) {
        if (~seen[w]) return w * 64 + __builtin_ctzll(~seen[w]) + 1;
    }
}
