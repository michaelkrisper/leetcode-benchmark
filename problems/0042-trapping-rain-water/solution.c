int trap(int* height, int heightSize) {
    int lo = 0, hi = heightSize - 1;
    int maxLo = 0, maxHi = 0, water = 0;
    while (lo < hi) {
        if (height[lo] < height[hi]) {
            if (height[lo] > maxLo) maxLo = height[lo];
            water += maxLo - height[lo++];
        } else {
            if (height[hi] > maxHi) maxHi = height[hi];
            water += maxHi - height[hi--];
        }
    }
    return water;
}
