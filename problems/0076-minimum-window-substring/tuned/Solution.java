// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
// @in s byte[] = $.getBytes()
// @in t byte[] = $.getBytes()
class Solution {
    public String minWindow(byte[] s, byte[] t) {
        int[] need = new int[128]; // letters of t minus letters in the window
        for (byte c : t) need[c]++;
        int missing = t.length, start = 0, left = 0, best = s.length + 1;
        for (int right = 0; right < s.length; right++) {
            missing -= need[s[right]]-- > 0 ? 1 : 0;
            if (right - left + 1 >= best) missing += ++need[s[left++]] > 0 ? 1 : 0;
            while (missing == 0) {
                start = left;
                best = right - left + 1;
                missing += ++need[s[left++]] > 0 ? 1 : 0;
            }
        }
        return best > s.length ? "" : new String(s, start, best);
    }
}
