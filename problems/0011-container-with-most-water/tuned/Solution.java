// @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area; the jump is well predicted
class Solution {
    public int maxArea(int[] height) {
        int l = 0, r = height.length - 1, best = 0;
        while (l < r) {
            int low = Math.min(height[l], height[r]);
            best = Math.max(best, low * (r - l));
            if (height[l] == low) l = next(height, l, r, low);
            else r = previous(height, l, r, low);
        }
        return best;
    }

    private static int next(int[] height, int l, int r, int low) {
        while (l < r && height[l] <= low) l++;
        return l;
    }

    private static int previous(int[] height, int l, int r, int low) {
        while (l < r && height[r] <= low) r--;
        return r;
    }
}
