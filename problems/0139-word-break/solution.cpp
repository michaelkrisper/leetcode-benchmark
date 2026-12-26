class Solution {
public:
    bool wordBreak(string s, vector<string>& wordDict) {
        unordered_set<string_view> words(wordDict.begin(), wordDict.end());
        int n = s.size(), longest = 0;
        for (const string& w : wordDict) longest = max(longest, (int)w.size());
        string_view text = s;
        vector<char> ok(n + 1);  // ok[i]: the first i letters can be split
        ok[0] = true;
        for (int i = 1; i <= n; ++i) {
            for (int k = 1; k <= min(i, longest); ++k) {
                if (ok[i - k] && words.contains(text.substr(i - k, k))) {
                    ok[i] = true;
                    break;
                }
            }
        }
        return ok[n];
    }
};
