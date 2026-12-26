int rob(int* nums, int numsSize) {
    int prev = 0, cur = 0;  // best loot without and with the last house considered
    for (int i = 0; i < numsSize; i++) {
        int next = prev + nums[i] > cur ? prev + nums[i] : cur;
        prev = cur;
        cur = next;
    }
    return cur;
}
