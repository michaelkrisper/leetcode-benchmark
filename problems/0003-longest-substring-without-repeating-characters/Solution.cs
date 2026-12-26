public class Solution
{
    public int LengthOfLongestSubstring(string s)
    {
        var last = new int[128];  // 1 + last index of each ASCII char = earliest valid window start
        int start = 0, best = 0;
        for (int i = 0; i < s.Length; i++)
        {
            char c = s[i];
            start = Math.Max(start, last[c]);
            last[c] = i + 1;
            best = Math.Max(best, i + 1 - start);
        }
        return best;
    }
}
