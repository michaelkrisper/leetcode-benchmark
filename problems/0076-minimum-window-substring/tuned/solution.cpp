// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
class Solution {
public:
    string minWindow(string_view s, string_view t) {
        array<int, 128> need{};  // letters of t minus letters in the window
        int n = s.size(), missing = t.size(), start = 0, left = 0, best = n + 1;
        for (char c : t) ++need[c];
        for (int right = 0; right < n; ++right) {
            missing -= need[s[right]]-- > 0;
            if (right - left + 1 >= best) missing += ++need[s[left++]] > 0;
            while (missing == 0) {
                start = left;
                best = right - left + 1;
                missing += ++need[s[left++]] > 0;
            }
        }
        return best > n ? "" : string(s.substr(start, best));
    }
};
