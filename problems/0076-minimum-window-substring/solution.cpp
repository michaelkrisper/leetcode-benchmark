class Solution {
public:
    string minWindow(string s, string t) {
        array<int, 128> need{};
        for (char c : t) ++need[c];
        int missing = t.size();
        int start = 0, best = INT_MAX;
        int left = 0;
        for (int right = 0; right < (int)s.size(); ++right) {
            if (need[s[right]]-- > 0) --missing;
            while (missing == 0) {
                if (right + 1 - left < best) {
                    start = left;
                    best = right + 1 - left;
                }
                if (++need[s[left++]] > 0) ++missing;
            }
        }
        return best == INT_MAX ? "" : s.substr(start, best);
    }
};
