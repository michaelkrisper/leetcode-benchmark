// @algo Works in blocks of 32 bars: if the whole block is below the current level, its water is just width * level - sum (SIMD), only blocks with a new maximum are walked bar by bar
enum { BLOCK = 32 };

// water on the way to the highest bar: n bars from h on, to the right (step 1) or to the left (step -1)
static int side(const int* h, int n, int step) {
    int level = 0, water = 0;
    for (; n > 0; n -= BLOCK, h += step * BLOCK) {
        int size = n < BLOCK ? n : BLOCK, high = 0, sum = 0;
        const int* block = step > 0 ? h : h - size + 1;
        for (int i = 0; i < size; i++) {
            high = block[i] > high ? block[i] : high;
            sum += block[i];
        }
        water -= sum;
        if (high <= level) {
            water += size * level;
            continue;
        }
        for (int i = 0; i < size; i++) {
            level = h[i * step] > level ? h[i * step] : level;
            water += level;
        }
    }
    return water;
}

int trap(int* height, int heightSize) {
    int top = 0, highest = 0;
    for (int i = 0; i < heightSize; i++) top = height[i] > top ? height[i] : top;
    while (height[highest] < top) highest++;
    return side(height, highest, 1) + side(height + heightSize - 1, heightSize - 1 - highest, -1);
}
