class Solution {
public:
    bool isMatch(string s, string p) {
        int m = s.size(), n = p.size();
        // dp[i][j]: s[0..i) matches p[0..j)
        vector<vector<bool>> dp(m + 1, vector<bool>(n + 1, false));
        dp[0][0] = true;
        for (int i = 0; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (p[j - 1] == '*')
                    // zero occurrences of p[j-2], or one more if it matches s[i-1]
                    dp[i][j] = dp[i][j - 2] || (i > 0 && (p[j - 2] == s[i - 1] || p[j - 2] == '.') && dp[i - 1][j]);
                else
                    dp[i][j] = i > 0 && (p[j - 1] == s[i - 1] || p[j - 1] == '.') && dp[i - 1][j - 1];
            }
        }
        return dp[m][n];
    }
};
