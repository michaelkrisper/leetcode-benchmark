public class Solution
{
    public bool IsMatch(string s, string p)
    {
        int m = s.Length, n = p.Length;
        // dp[i, j]: s[..i] matches p[..j]
        var dp = new bool[m + 1, n + 1];
        dp[0, 0] = true;
        for (int i = 0; i <= m; i++)
        {
            for (int j = 1; j <= n; j++)
            {
                if (p[j - 1] == '*')
                    // zero occurrences of p[j-2], or one more if it matches s[i-1]
                    dp[i, j] = dp[i, j - 2] || (i > 0 && (p[j - 2] == s[i - 1] || p[j - 2] == '.') && dp[i - 1, j]);
                else
                    dp[i, j] = i > 0 && (p[j - 1] == s[i - 1] || p[j - 1] == '.') && dp[i - 1, j - 1];
            }
        }
        return dp[m, n];
    }
}
