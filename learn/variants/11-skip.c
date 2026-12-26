int maxArea(int* height, int heightSize) {
    int lo = 0, hi = heightSize - 1;
    int best = 0;
    while (lo < hi) {
        int width = hi - lo;
        int h = height[lo] < height[hi] ? height[lo] : height[hi];
        if (h * width > best) best = h * width;
        while (lo < hi && height[lo] <= h) lo++;
        while (lo < hi && height[hi] <= h) hi--;
    }
    return best;
}
