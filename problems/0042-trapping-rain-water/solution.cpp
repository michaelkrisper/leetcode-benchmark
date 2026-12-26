class Solution {
public:
    int trap(vector<int>& height) {
        int lo = 0, hi = (int)height.size() - 1;
        int maxLo = 0, maxHi = 0, water = 0;
        while (lo < hi) {
            if (height[lo] < height[hi]) {
                maxLo = max(maxLo, height[lo]);
                water += maxLo - height[lo++];
            } else {
                maxHi = max(maxHi, height[hi]);
                water += maxHi - height[hi--];
            }
        }
        return water;
    }
};
