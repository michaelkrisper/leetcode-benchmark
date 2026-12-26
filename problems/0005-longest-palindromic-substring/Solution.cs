public class Solution
{
    public string LongestPalindrome(string s)
    {
        int start = 0, best = 0;
        for (int i = 0; i < s.Length; i++)
        {
            int len = Math.Max(Expand(s, i, i), Expand(s, i, i + 1));
            if (len > best)
            {
                start = i - (len - 1) / 2;
                best = len;
            }
        }
        return s.Substring(start, best);
    }

    private static int Expand(string s, int lo, int hi)
    {
        while (lo >= 0 && hi < s.Length && s[lo] == s[hi])
        {
            lo--;
            hi++;
        }
        return hi - lo - 1;
    }
}
