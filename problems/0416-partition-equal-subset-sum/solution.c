bool canPartition(int* nums, int numsSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    if (total % 2) return false;
    int half = total / 2;
    bool* possible = calloc(half + 1, sizeof(bool));  // sums of subsets of the numbers so far
    possible[0] = true;
    for (int i = 0; i < numsSize; i++) {
        for (int s = half; s >= nums[i]; s--) {
            if (possible[s - nums[i]]) possible[s] = true;
        }
    }
    bool res = possible[half];
    free(possible);
    return res;
}
