// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
// @in s byte[] = $.getBytes()
// @in p byte[] = $.getBytes()
// @out int[] = $
class Solution {
    public int[] findAnagrams(byte[] s, byte[] p) {
        int m = p.length, missing = m, size = 0;
        if (m > s.length) return new int[0];
        int[] need = new int[128]; // letters of p minus letters in the window
        for (byte c : p) need[c]++;
        for (int i = 0; i < m; i++) missing -= need[s[i]]-- > 0 ? 1 : 0;
        int[] res = new int[s.length - m + 2];
        size += missing == 0 ? 1 : 0;
        for (int i = m; i < s.length; i++) {
            missing -= need[s[i]]-- > 0 ? 1 : 0;
            missing += ++need[s[i - m]] > 0 ? 1 : 0;
            res[size] = i - m + 1;
            size += missing == 0 ? 1 : 0;
        }
        return Arrays.copyOf(res, size);
    }
}
