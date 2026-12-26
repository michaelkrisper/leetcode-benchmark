public class Solution
{
    public bool WordBreak(string s, IList<string> wordDict)
    {
        var words = new HashSet<string>(wordDict).GetAlternateLookup<ReadOnlySpan<char>>();
        int longest = 0;
        foreach (string w in wordDict) longest = Math.Max(longest, w.Length);
        var ok = new bool[s.Length + 1];  // ok[i]: the first i letters can be split
        ok[0] = true;
        for (int i = 1; i <= s.Length; i++)
        {
            for (int k = 1; k <= Math.Min(i, longest); k++)
            {
                if (ok[i - k] && words.Contains(s.AsSpan(i - k, k)))
                {
                    ok[i] = true;
                    break;
                }
            }
        }
        return ok[s.Length];
    }
}
