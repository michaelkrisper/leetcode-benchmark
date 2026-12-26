class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size();
        int best = 0;
        vector<int> stack;  // indices of bars with increasing height
        for (int i = 0; i <= n; ++i) {
            int h = i < n ? heights[i] : 0;
            while (!stack.empty() && heights[stack.back()] >= h) {
                int height = heights[stack.back()];
                stack.pop_back();
                int left = stack.empty() ? 0 : stack.back() + 1;
                best = max(best, height * (i - left));
            }
            stack.push_back(i);
        }
        return best;
    }
};
