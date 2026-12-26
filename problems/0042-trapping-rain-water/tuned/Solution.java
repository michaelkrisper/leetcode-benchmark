// @algo Works in blocks of 128 bars: if the whole block is below the current level, its water is just width * level - sum (SIMD by the JIT), only blocks with a new maximum are walked bar by bar
class Solution {
    private static final int BLOCK = 128;

    public int trap(int[] height) {
        int top = high(height, 0, height.length), highest = 0;
        while (height[highest] < top) highest++;
        int water = 0, level = 0;
        for (int from = 0; from < highest; from += BLOCK) {
            int to = Math.min(highest, from + BLOCK);
            water -= sum(height, from, to);
            if (high(height, from, to) <= level) {
                water += (to - from) * level;
                continue;
            }
            for (int i = from; i < to; i++) {
                level = Math.max(level, height[i]);
                water += level;
            }
        }
        level = 0;
        for (int to = height.length; to > highest + 1; to -= BLOCK) {
            int from = Math.max(highest + 1, to - BLOCK);
            water -= sum(height, from, to);
            if (high(height, from, to) <= level) {
                water += (to - from) * level;
                continue;
            }
            for (int i = to - 1; i >= from; i--) {
                level = Math.max(level, height[i]);
                water += level;
            }
        }
        return water;
    }

    private static int high(int[] height, int from, int to) {
        int high = 0;
        for (int i = from; i < to; i++) high = Math.max(high, height[i]);
        return high;
    }

    private static int sum(int[] height, int from, int to) {
        int sum = 0;
        for (int i = from; i < to; i++) sum += height[i];
        return sum;
    }
}
