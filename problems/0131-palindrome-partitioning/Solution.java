class Solution {
    public List<List<String>> partition(String s) {
        int n = s.length();
        var pal = new boolean[n][n];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) pal[i][j] = s.charAt(i) == s.charAt(j) && (j - i < 2 || pal[i + 1][j - 1]);
        }
        var res = new ArrayList<List<String>>();
        extend(s, pal, 0, new ArrayList<>(), res);
        return res;
    }

    private static void extend(String s, boolean[][] pal, int start, List<String> path, List<List<String>> res) {
        if (start == s.length()) {
            res.add(new ArrayList<>(path));
            return;
        }
        for (int end = start; end < s.length(); end++) {
            if (!pal[start][end]) continue;
            path.add(s.substring(start, end + 1));
            extend(s, pal, end + 1, path, res);
            path.removeLast();
        }
    }
}
