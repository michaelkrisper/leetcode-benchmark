/**
 * @param {string} s
 * @param {string} p
 * @return {boolean}
 */
var isMatch = function (s, p) {
    const m = s.length, n = p.length;
    // dp[i][j]: s.slice(0, i) matches p.slice(0, j)
    const dp = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(false));
    dp[0][0] = true;
    for (let i = 0; i <= m; i++) {
        for (let j = 1; j <= n; j++) {
            if (p[j - 1] === '*') {
                // zero occurrences of p[j-2], or one more if it matches s[i-1]
                dp[i][j] = dp[i][j - 2] || (i > 0 && (p[j - 2] === s[i - 1] || p[j - 2] === '.') && dp[i - 1][j]);
            } else {
                dp[i][j] = i > 0 && (p[j - 1] === s[i - 1] || p[j - 1] === '.') && dp[i - 1][j - 1];
            }
        }
    }
    return dp[m][n];
};
