// @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area. The search for the next higher line runs in blocks with SIMD
enum { BLOCK = 32 };

// is a line in this block higher?
static bool higher(const int* height, int than) {
    int any = 0;
    for (int i = 0; i < BLOCK; i++) any |= height[i] > than;
    return any;
}

int maxArea(int* height, int heightSize) {
    int l = 0, r = heightSize - 1, best = 0;
    while (l < r) {
        int low = height[l] < height[r] ? height[l] : height[r], area = low * (r - l);
        best = area > best ? area : best;
        if (height[l] <= low) {
            while (l + BLOCK <= r && !higher(height + l, low)) l += BLOCK;
            while (l < r && height[l] <= low) l++;
        } else {
            while (r - BLOCK >= l && !higher(height + r - BLOCK + 1, low)) r -= BLOCK;
            while (l < r && height[r] <= low) r--;
        }
    }
    return best;
}
