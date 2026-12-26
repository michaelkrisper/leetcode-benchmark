impl Solution {
    pub fn is_match(s: String, p: String) -> bool {
        let (s, p) = (s.as_bytes(), p.as_bytes());
        let (m, n) = (s.len(), p.len());
        // dp[i][j]: s[..i] matches p[..j]
        let mut dp = vec![vec![false; n + 1]; m + 1];
        dp[0][0] = true;
        for i in 0..=m {
            for j in 1..=n {
                dp[i][j] = if p[j - 1] == b'*' {
                    // zero occurrences of p[j-2], or one more if it matches s[i-1]
                    dp[i][j - 2] || (i > 0 && (p[j - 2] == s[i - 1] || p[j - 2] == b'.') && dp[i - 1][j])
                } else {
                    i > 0 && (p[j - 1] == s[i - 1] || p[j - 1] == b'.') && dp[i - 1][j - 1]
                };
            }
        }
        dp[m][n]
    }
}
