// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
public class Solution
{
    public string MinWindow(string s, string t)
    {
        Span<int> need = stackalloc int[128]; // letters of t minus letters in the window
        need.Clear();
        foreach (char c in t) need[c]++;
        int missing = t.Length, start = 0, left = 0, best = s.Length + 1;
        for (int right = 0; right < s.Length; right++)
        {
            missing -= need[s[right]]-- > 0 ? 1 : 0;
            if (right - left + 1 >= best) missing += ++need[s[left++]] > 0 ? 1 : 0;
            while (missing == 0)
            {
                start = left;
                best = right - left + 1;
                missing += ++need[s[left++]] > 0 ? 1 : 0;
            }
        }
        return best > s.Length ? "" : s.Substring(start, best);
    }
}
