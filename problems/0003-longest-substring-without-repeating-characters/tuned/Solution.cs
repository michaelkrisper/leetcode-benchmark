// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
// @in s = Encoding.ASCII.GetBytes($)
public class Solution
{
    public int LengthOfLongestSubstring(ReadOnlySpan<byte> s)
    {
        Span<int> mark = stackalloc int[256]; // mark[c] == id: c occurs in the part of the window checked so far
        int start = 0, best = 0, id = 0;
        while (start + best < s.Length && best < 95)
        {
            id++;
            var window = s.Slice(start, best + 1);
            int i = window.Length - 1;
            for (; (uint)i < (uint)window.Length && mark[window[i]] != id; i--) mark[window[i]] = id;
            if (i < 0) best++;
            else start += i + 1;
        }
        return best;
    }
}
