// @algo Works in blocks of 32 bars: if the whole block is below the current level, its water is just width * level - sum (SIMD), only blocks with a new maximum are walked bar by bar
class Solution {
    // water on the way to the highest bar: n bars from h on, to the right (step 1) or to the left (step -1)
    static int side(const int* h, int n, int step) {
        int level = 0, water = 0;
        for (; n > 0; n -= 32, h += step * 32) {
            int size = min(n, 32), high = 0, sum = 0;
            for (int x : span(step > 0 ? h : h - size + 1, size)) high = max(high, x), sum += x;
            water -= sum;
            if (high <= level) {
                water += size * level;
                continue;
            }
            for (int i = 0; i < size; ++i) {
                level = max(level, h[i * step]);
                water += level;
            }
        }
        return water;
    }

public:
    int trap(span<const int> height) {
        int top = 0, highest = 0, n = height.size();
        for (int h : height) top = max(top, h);
        while (height[highest] < top) ++highest;
        return side(&height[0], highest, 1) + side(&height[n - 1], n - 1 - highest, -1);
    }
};
