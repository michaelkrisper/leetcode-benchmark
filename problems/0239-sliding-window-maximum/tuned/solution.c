// @algo SIMD: doubles the window width in each pass (maximum of two half windows), 16 short numbers at once
// @in nums Shorts = toShorts($)
// @out Shorts = toInts($)
typedef struct {
    short* at;
    int size;
} Shorts;

static Shorts toShorts(int* nums, int n) {
    Shorts s = {malloc(n * sizeof(short)), n};
    for (int i = 0; i < n; i++) s.at[i] = nums[i];
    return s;
}

static int* toInts(Shorts s, int* size) {
    int* out = malloc(s.size * sizeof(int));
    for (int i = 0; i < s.size; i++) out[i] = s.at[i];
    *size = s.size;
    return out;
}

Shorts maxSlidingWindow(Shorts nums, int k) {
    int n = nums.size;
    short* best = malloc(n * sizeof(short));  // maximum of the next width numbers
    memcpy(best, nums.at, n * sizeof(short));
    for (int width = 1, step; width < k; width += step) {
        step = width < k - width ? width : k - width;
        n -= step;
#pragma clang loop vectorize(assume_safety)
        for (int i = 0; i < n; i++) best[i] = best[i] > best[i + step] ? best[i] : best[i + step];
    }
    return (Shorts){best, n};
}
