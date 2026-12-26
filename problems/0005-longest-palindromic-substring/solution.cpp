class Solution {
public:
    string longestPalindrome(string s) {
        int n = s.size();
        int start = 0, best = 0;
        auto expand = [&](int lo, int hi) {
            while (lo >= 0 && hi < n && s[lo] == s[hi]) {
                --lo;
                ++hi;
            }
            return hi - lo - 1;
        };
        for (int i = 0; i < n; ++i) {
            int len = max(expand(i, i), expand(i, i + 1));
            if (len > best) {
                start = i - (len - 1) / 2;
                best = len;
            }
        }
        return s.substr(start, best);
    }
};
