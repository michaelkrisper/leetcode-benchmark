// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
public class Solution
{
    public int[] FindAnagrams(string s, string p)
    {
        int m = p.Length, missing = m, size = 0;
        if (m > s.Length) return [];
        Span<int> need = stackalloc int[128]; // letters of p minus letters in the window
        need.Clear();
        foreach (char c in p) need[c]++;
        for (int i = 0; i < m; i++) missing -= need[s[i]]-- > 0 ? 1 : 0;
        var res = new int[s.Length - m + 2];
        size += missing == 0 ? 1 : 0;
        for (int i = m; i < s.Length; i++)
        {
            missing -= need[s[i]]-- > 0 ? 1 : 0;
            missing += ++need[s[i - m]] > 0 ? 1 : 0;
            res[size] = i - m + 1;
            size += missing == 0 ? 1 : 0;
        }
        return res[..size];
    }
}
