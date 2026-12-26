class Solution {
    public int lengthOfLongestSubstring(String s) {
        var last = new int[128]; // 1 + last index of each ASCII char = earliest valid window start
        int start = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            start = Math.max(start, last[c]);
            last[c] = i + 1;
            best = Math.max(best, i + 1 - start);
        }
        return best;
    }
}
