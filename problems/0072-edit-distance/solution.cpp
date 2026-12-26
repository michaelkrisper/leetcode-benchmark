class Solution {
public:
    int minDistance(string word1, string word2) {
        int n = word2.size();
        vector<int> row(n + 1);  // distances from the current prefix of word1 to all prefixes of word2
        iota(row.begin(), row.end(), 0);
        for (char a : word1) {
            int diag = row[0]++;
            for (int j = 1; j <= n; ++j) {
                int above = row[j];
                row[j] = a == word2[j - 1] ? diag : min({diag, above, row[j - 1]}) + 1;
                diag = above;
            }
        }
        return row[n];
    }
};
