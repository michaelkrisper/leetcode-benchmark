func isMatch(s string, p string) bool {
	m, n := len(s), len(p)
	// dp[i][j]: s[:i] matches p[:j]
	dp := make([][]bool, m+1)
	for i := range dp {
		dp[i] = make([]bool, n+1)
	}
	dp[0][0] = true
	for i := 0; i <= m; i++ {
		for j := 1; j <= n; j++ {
			if p[j-1] == '*' {
				// zero occurrences of p[j-2], or one more if it matches s[i-1]
				dp[i][j] = dp[i][j-2] || (i > 0 && (p[j-2] == s[i-1] || p[j-2] == '.') && dp[i-1][j])
			} else {
				dp[i][j] = i > 0 && (p[j-1] == s[i-1] || p[j-1] == '.') && dp[i-1][j-1]
			}
		}
	}
	return dp[m][n]
}
