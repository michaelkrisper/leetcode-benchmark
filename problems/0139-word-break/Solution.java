class Solution {
    public boolean wordBreak(String s, List<String> wordDict) {
        var words = new HashSet<String>(wordDict);
        int longest = 0;
        for (String w : wordDict) longest = Math.max(longest, w.length());
        var ok = new boolean[s.length() + 1]; // ok[i]: the first i letters can be split
        ok[0] = true;
        for (int i = 1; i <= s.length(); i++) {
            for (int k = 1; k <= Math.min(i, longest); k++) {
                if (ok[i - k] && words.contains(s.substring(i - k, i))) {
                    ok[i] = true;
                    break;
                }
            }
        }
        return ok[s.length()];
    }
}
