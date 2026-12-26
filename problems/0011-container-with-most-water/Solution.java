class Solution {
    public int maxArea(int[] height) {
        int lo = 0, hi = height.length - 1;
        int best = 0;
        while (lo < hi) {
            int width = hi - lo;
            int h = height[lo] < height[hi] ? height[lo++] : height[hi--];
            best = Math.max(best, h * width);
        }
        return best;
    }
}
