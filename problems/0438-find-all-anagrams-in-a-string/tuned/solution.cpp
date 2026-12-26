// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
class Solution {
public:
    vector<int> findAnagrams(string_view s, string_view p) {
        array<int, 128> need{};  // letters of p minus letters in the window
        size_t m = p.size(), missing = m, size = 0;
        if (m > s.size()) return {};
        vector<int> res(s.size() - m + 2);
        for (char c : p) ++need[c];
        for (size_t i = 0; i < m; ++i) missing -= need[s[i]]-- > 0;
        size += !missing;
        for (size_t i = m; i < s.size(); ++i) {
            missing -= need[s[i]]-- > 0;
            missing += ++need[s[i - m]] > 0;
            res[size] = i - m + 1;
            size += !missing;
        }
        res.resize(size);
        return res;
    }
};
