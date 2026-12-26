class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        int n = text2.length();
        var row = new int[n + 1]; // row[j]: result for the current prefix of text1 and the first j of text2
        for (int i = 0; i < text1.length(); i++) {
            char a = text1.charAt(i);
            int diag = 0;
            for (int j = 1; j <= n; j++) {
                int up = row[j];
                row[j] = a == text2.charAt(j - 1) ? diag + 1 : Math.max(up, row[j - 1]);
                diag = up;
            }
        }
        return row[n];
    }
}
