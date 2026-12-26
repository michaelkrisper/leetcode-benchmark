class Solution {
public:
    int maxArea(vector<int>& height) {
        int lo = 0, hi = (int)height.size() - 1;
        int best = 0;
        while (lo < hi) {
            int width = hi - lo;
            int h = height[lo] < height[hi] ? height[lo++] : height[hi--];
            best = max(best, h * width);
        }
        return best;
    }
};
