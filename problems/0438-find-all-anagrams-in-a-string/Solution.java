class Solution {
    public List<Integer> findAnagrams(String s, String p) {
        var need = new int[26]; // letters of p minus letters in the window
        for (int i = 0; i < p.length(); i++) need[p.charAt(i) - 'a']++;
        int m = p.length(), missing = m;
        var res = new ArrayList<Integer>();
        for (int i = 0; i < s.length(); i++) {
            if (need[s.charAt(i) - 'a']-- > 0) missing--;
            if (i >= m && ++need[s.charAt(i - m) - 'a'] > 0) missing++;
            if (missing == 0) res.add(i - m + 1);
        }
        return res;
    }
}
