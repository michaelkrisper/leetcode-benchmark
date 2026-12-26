public class Solution
{
    public int MinDistance(string word1, string word2)
    {
        int n = word2.Length;
        var row = new int[n + 1];  // distances from the current prefix of word1 to all prefixes of word2
        for (int j = 0; j <= n; j++) row[j] = j;
        foreach (char a in word1)
        {
            int diag = row[0]++;
            for (int j = 1; j <= n; j++)
            {
                int above = row[j];
                row[j] = a == word2[j - 1] ? diag : Math.Min(Math.Min(diag, above), row[j - 1]) + 1;
                diag = above;
            }
        }
        return row[n];
    }
}
