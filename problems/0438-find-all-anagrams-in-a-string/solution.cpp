class Solution {
public:
    vector<int> findAnagrams(string s, string p) {
        int need[26] = {};  // letters of p minus letters in the window
        for (char c : p) ++need[c - 'a'];
        int m = p.size(), missing = m;
        vector<int> res;
        for (int i = 0; i < (int)s.size(); ++i) {
            if (need[s[i] - 'a']-- > 0) --missing;
            if (i >= m && ++need[s[i - m] - 'a'] > 0) ++missing;
            if (missing == 0) res.push_back(i - m + 1);
        }
        return res;
    }
};
