// @algo All reachable sums as a bit set: "+ x" is a shift by x bits, one machine word handles 64 sums at once
bool canPartition(int* nums, int numsSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    if (total % 2) return false;
    int half = total / 2, words = half / 64 + 1;
    uint64_t sums[2][160 + 2] = {{0, 0, 1}};  // bit s + 128: s is a sum of a subset
    for (int i = 0; i < numsSize; i++) {
        uint64_t *from = sums[i % 2] + 2, *to = sums[1 - i % 2] + 2;
        int skip = nums[i] / 64, shift = nums[i] % 64;
        for (int w = 0; w < words; w++) to[w] = from[w] | from[w - skip] << shift | from[w - skip - 1] >> 1 >> (63 - shift);
    }
    return sums[numsSize % 2][2 + half / 64] >> half % 64 & 1;
}
