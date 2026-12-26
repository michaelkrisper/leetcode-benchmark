class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end(), [](const auto& a, const auto& b) { return a[0] < b[0]; });
        vector<vector<int>> res;
        for (const auto& interval : intervals) {
            if (!res.empty() && interval[0] <= res.back()[1]) {
                res.back()[1] = max(res.back()[1], interval[1]);
            } else {
                res.push_back({interval[0], interval[1]});
            }
        }
        return res;
    }
};
