// @algo Linear SIMD count instead of a binary search: how many ends are smaller than x? 16 comparisons at once and no unpredictable jump
int lengthOfLIS(int* nums, int numsSize) {
    short tails[2501];  // tails[k]: smallest end of an increasing subsequence of length k + 1
    int size = 0;
    for (int i = 0; i < numsSize; i++) {
        short x = nums[i], at = 0;
        for (int k = 0; k < size; k++) at += tails[k] < x;
        tails[at] = x;
        size += at == size;
    }
    return size;
}
