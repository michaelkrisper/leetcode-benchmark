class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length;
        int best = 0;
        var stack = new int[n + 1]; // indices of bars with increasing height
        int top = 0;
        for (int i = 0; i <= n; i++) {
            int h = i < n ? heights[i] : 0;
            while (top > 0 && heights[stack[top - 1]] >= h) {
                int height = heights[stack[--top]];
                int left = top > 0 ? stack[top - 1] + 1 : 0;
                best = Math.max(best, height * (i - left));
            }
            stack[top++] = i;
        }
        return best;
    }
}
