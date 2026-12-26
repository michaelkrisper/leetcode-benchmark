// @algo Counting instead of sorting: first 157 coarse classes, then only the class with the result in detail
int findKthLargest(int* nums, int numsSize, int k) {
    enum { LIMIT = 10000 };
    int classes[LIMIT * 2 / 128 + 1] = {0}, exact[128] = {0};
    for (int i = 0; i < numsSize; i++) classes[(unsigned)(nums[i] + LIMIT) / 128]++;
    int c = LIMIT * 2 / 128, v = 127;
    while (classes[c] < k) k -= classes[c--];
    int least = 128 * c - LIMIT;
    for (int i = 0; i < numsSize; i++) {
        unsigned offset = nums[i] - least;
        if (offset < 128) exact[offset]++;
    }
    while (exact[v] < k) k -= exact[v--];
    return least + v;
}
