// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
class Solution {
public:
    int lengthOfLongestSubstring(string_view s) {
        array<int, 128> mark{};  // mark[c] == id: c occurs in the part of the window checked so far
        int n = s.size(), best = 0, id = 0;
        for (int start = 0; start + best < n && best < 95;) {
            int i = start + best;
            for (++id; i >= start && mark[s[i]] != id; --i) mark[s[i]] = id;
            if (i < start) ++best;
            else start = i + 1;
        }
        return best;
    }
};
