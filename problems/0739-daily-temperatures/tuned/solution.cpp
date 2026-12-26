// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
class Solution {
public:
    vector<int> dailyTemperatures(span<const int> temperatures) {
        array<int, 72> day;  // next day with each temperature - 30; place 71: no warmer day
        using Mask = unsigned __int128;
        Mask warmer = (Mask)1 << 71;  // temperatures that a day before could be waiting for
        vector<int> res(temperatures.size());
        for (int i = temperatures.size() - 1; i >= 0; --i) {
            int t = temperatures[i] - 30;
            day[71] = i;
            warmer &= ~(Mask)1 << t;
            uint64_t low = warmer, high = warmer >> 64;
            res[i] = day[low ? countr_zero(low) : 64 + countr_zero(high)] - i;
            warmer |= (Mask)1 << t;
            day[t] = i;
        }
        return res;
    }
};
