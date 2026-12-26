class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        int n = text2.size();
        vector<int> row(n + 1);  // row[j]: result for the current prefix of text1 and text2[:j]
        for (char a : text1) {
            int diag = 0;
            for (int j = 1; j <= n; ++j) {
                int up = row[j];
                row[j] = a == text2[j - 1] ? diag + 1 : max(up, row[j - 1]);
                diag = up;
            }
        }
        return row[n];
    }
};
