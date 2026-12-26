bool isMatch(char* s, char* p) {
    int m = strlen(s), n = strlen(p);
    // dp[i][j]: first i chars of s match first j chars of p
    bool dp[m + 1][n + 1];
    memset(dp, 0, sizeof(dp));
    dp[0][0] = true;
    for (int i = 0; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (p[j - 1] == '*')
                // zero occurrences of p[j-2], or one more if it matches s[i-1]
                dp[i][j] = dp[i][j - 2] || (i > 0 && (p[j - 2] == s[i - 1] || p[j - 2] == '.') && dp[i - 1][j]);
            else
                dp[i][j] = i > 0 && (p[j - 1] == s[i - 1] || p[j - 1] == '.') && dp[i - 1][j - 1];
        }
    }
    return dp[m][n];
}
