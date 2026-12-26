class Solution {
    public int minDistance(String word1, String word2) {
        int n = word2.length();
        var row = new int[n + 1]; // distances from the current prefix of word1 to all prefixes of word2
        for (int j = 0; j <= n; j++) row[j] = j;
        for (int i = 0; i < word1.length(); i++) {
            char a = word1.charAt(i);
            int diag = row[0]++;
            for (int j = 1; j <= n; j++) {
                int above = row[j];
                row[j] = a == word2.charAt(j - 1) ? diag : Math.min(Math.min(diag, above), row[j - 1]) + 1;
                diag = above;
            }
        }
        return row[n];
    }
}
