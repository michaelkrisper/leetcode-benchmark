class Solution {
    public boolean isMatch(String s, String p) {
        int m = s.length(), n = p.length();
        // dp[i][j]: the first i chars of s match the first j of p
        var dp = new boolean[m + 1][n + 1];
        dp[0][0] = true;
        for (int i = 0; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                char c = p.charAt(j - 1);
                if (c == '*') {
                    // zero occurrences of the char before, or one more if it matches s[i-1]
                    char prev = p.charAt(j - 2);
                    dp[i][j] = dp[i][j - 2] || i > 0 && (prev == s.charAt(i - 1) || prev == '.') && dp[i - 1][j];
                } else {
                    dp[i][j] = i > 0 && (c == s.charAt(i - 1) || c == '.') && dp[i - 1][j - 1];
                }
            }
        }
        return dp[m][n];
    }
}
