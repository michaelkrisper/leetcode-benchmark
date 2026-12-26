// @algo Guesses a random element and counts it with SIMD: two tries are enough on average, because more than half of the elements are equal
static int count(const int* nums, int n, int x) {
    int hits = 0;
    for (int i = 0; i < n; i++) hits += nums[i] == x;
    return hits;
}

int majorityElement(int* nums, int numsSize) {
    static uint32_t random = 1;
    for (;;) {
        random = random * 1664525 + 1013904223;
        int x = nums[(uint64_t)random * numsSize >> 32];
        if (count(nums, numsSize, x) > numsSize / 2) return x;
    }
}
