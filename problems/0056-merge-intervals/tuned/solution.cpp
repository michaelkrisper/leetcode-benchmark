// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals = toPairs($)
// @out = toRows($)
struct Interval {
    int start, end;
};

vector<Interval> toPairs(const vector<vector<int>>& rows) {
    vector<Interval> out;
    for (auto& r : rows) out.push_back({r[0], r[1]});
    return out;
}

vector<vector<int>> toRows(const vector<Interval>& pairs) {
    vector<vector<int>> out;
    for (auto [start, end] : pairs) out.push_back({start, end});
    return out;
}

class Solution {
public:
    vector<Interval> merge(span<const Interval> intervals) {
        array<short, 10001> reach;  // furthest end of the intervals with this start, -1 = none
        reach.fill(-1);
        for (auto [start, end] : intervals) reach[start] = max<int>(reach[start], end);
        vector<Interval> res;
        res.reserve(intervals.size());
        for (int start = 0, end = -1; start <= 10000; ++start) {
            if (reach[start] <= end) continue;  // none or covered
            if (start > end) res.push_back({start, 0});
            res.back().end = end = reach[start];
        }
        return res;
    }
};
