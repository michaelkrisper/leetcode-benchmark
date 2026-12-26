// @algo SIMD: doubles the window width in each pass (maximum of two half windows), 16 short numbers at once
// @in nums = toShorts($)
// @out = toInts($)
vector<short> toShorts(const vector<int>& v) { return {v.begin(), v.end()}; }
vector<int> toInts(const vector<short>& v) { return {v.begin(), v.end()}; }

class Solution {
public:
    vector<short> maxSlidingWindow(const vector<short>& nums, int k) {
        vector<short> res = nums;  // maximum of the next width numbers
        short* best = res.data();
        int n = nums.size();
        for (int width = 1, step; width < k; width += step) {
            step = min(width, k - width);
            n -= step;
#pragma clang loop vectorize(assume_safety)
            for (int i = 0; i < n; ++i) best[i] = max(best[i], best[i + step]);
        }
        res.resize(n);
        return res;
    }
};
