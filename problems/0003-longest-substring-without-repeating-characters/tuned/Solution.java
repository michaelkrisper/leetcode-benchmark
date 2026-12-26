// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
// @in s byte[] = $.getBytes(java.nio.charset.StandardCharsets.ISO_8859_1)
class Solution {
    public int lengthOfLongestSubstring(byte[] s) {
        int[] mark = new int[128]; // mark[c] == id: c occurs in the part of the window checked so far
        int best = 0, id = 0;
        for (int start = 0; start + best < s.length && best < 95;) {
            int i = start + best;
            for (id++; i >= start && mark[s[i]] != id; i--) mark[s[i]] = id;
            if (i < start) best++;
            else start = i + 1;
        }
        return best;
    }
}
