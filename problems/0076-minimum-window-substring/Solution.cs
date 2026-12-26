public class Solution
{
    public string MinWindow(string s, string t)
    {
        var need = new int[128];
        foreach (char c in t) need[c]++;
        int missing = t.Length;
        int start = 0, best = int.MaxValue;
        int left = 0;
        for (int right = 0; right < s.Length; right++)
        {
            if (need[s[right]]-- > 0) missing--;
            while (missing == 0)
            {
                if (right + 1 - left < best)
                {
                    start = left;
                    best = right + 1 - left;
                }
                if (++need[s[left++]] > 0) missing++;
            }
        }
        return best == int.MaxValue ? "" : s.Substring(start, best);
    }
}
