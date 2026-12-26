class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int last[128] = {};  // 1 + last index of each ASCII char = earliest valid window start
        int start = 0, best = 0;
        for (int i = 0; i < (int)s.size(); ++i) {
            unsigned char c = s[i];
            start = max(start, last[c]);
            last[c] = i + 1;
            best = max(best, i + 1 - start);
        }
        return best;
    }
};
