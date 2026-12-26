public class Solution
{
    public int LongestCommonSubsequence(string text1, string text2)
    {
        int n = text2.Length;
        Span<int> row = stackalloc int[n + 1];  // row[j]: result for the current prefix of text1 and text2[..j]
        foreach (char a in text1)
        {
            int diag = 0;
            for (int j = 1; j <= n; j++)
            {
                int up = row[j];
                row[j] = a == text2[j - 1] ? diag + 1 : Math.Max(up, row[j - 1]);
                diag = up;
            }
        }
        return row[n];
    }
}
