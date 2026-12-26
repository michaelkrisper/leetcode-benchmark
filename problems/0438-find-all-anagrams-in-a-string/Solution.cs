public class Solution
{
    public IList<int> FindAnagrams(string s, string p)
    {
        var need = new int[26];  // letters of p minus letters in the window
        foreach (char c in p) need[c - 'a']++;
        int m = p.Length, missing = m;
        var res = new List<int>();
        for (int i = 0; i < s.Length; i++)
        {
            if (need[s[i] - 'a']-- > 0) missing--;
            if (i >= m && ++need[s[i - m] - 'a'] > 0) missing++;
            if (missing == 0) res.Add(i - m + 1);
        }
        return res;
    }
}
