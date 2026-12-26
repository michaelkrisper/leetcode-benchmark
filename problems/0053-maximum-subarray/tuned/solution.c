// @algo SIMD: 8 strips of the array at once, prefix sums with minimum, maximum and best subarray per strip, combined at the end
typedef int V __attribute__((vector_size(32)));

static V load(const int* lo, const int* hi) {
    V v;
    memcpy(&v, lo, 16);
    memcpy((int*)&v + 4, hi, 16);
    return v;
}

int maxSubArray(int* nums, int numsSize) {
    int len = numsSize / 32 * 4;  // 8 strips of this length, one per lane
    V sum = {0}, low = {0}, high = sum + INT_MIN, best = high;  // prefix sums of the strips
    for (const int *p = nums, *q = nums + 4 * len; p < nums + len; p += 4, q += 4) {
        V a = load(p, q), b = load(p + len, q + len), c = load(p + 2 * len, q + 2 * len), d = load(p + 3 * len, q + 3 * len);
        V ab = __builtin_shufflevector(a, b, 0, 8, 1, 9, 4, 12, 5, 13), cd = __builtin_shufflevector(c, d, 0, 8, 1, 9, 4, 12, 5, 13);
        V AB = __builtin_shufflevector(a, b, 2, 10, 3, 11, 6, 14, 7, 15), CD = __builtin_shufflevector(c, d, 2, 10, 3, 11, 6, 14, 7, 15);
        V rows[4] = {
            __builtin_shufflevector(ab, cd, 0, 1, 8, 9, 4, 5, 12, 13), __builtin_shufflevector(ab, cd, 2, 3, 10, 11, 6, 7, 14, 15),
            __builtin_shufflevector(AB, CD, 0, 1, 8, 9, 4, 5, 12, 13), __builtin_shufflevector(AB, CD, 2, 3, 10, 11, 6, 7, 14, 15)};
        for (int i = 0; i < 4; i++) {
            sum += rows[i];
            best = __builtin_elementwise_max(best, sum - low);
            low = __builtin_elementwise_min(low, sum);
            high = __builtin_elementwise_max(high, sum);
        }
    }
    int total = 0, lowest = 0, res = INT_MIN;
    for (int i = 0; i < 8 && len > 0; i++) {
        int across = total + high[i] - lowest;
        res = res > best[i] ? res : best[i];
        res = res > across ? res : across;
        lowest = lowest < total + low[i] ? lowest : total + low[i];
        total += sum[i];
    }
    for (int i = 8 * len; i < numsSize; i++) {
        total += nums[i];
        res = res > total - lowest ? res : total - lowest;
        lowest = lowest < total ? lowest : total;
    }
    return res;
}
