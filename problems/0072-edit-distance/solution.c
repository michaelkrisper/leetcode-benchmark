int minDistance(char* word1, char* word2) {
    int n = strlen(word2);
    int row[n + 1];  // distances from the current prefix of word1 to all prefixes of word2
    for (int j = 0; j <= n; j++) row[j] = j;
    for (; *word1; word1++) {
        int diag = row[0]++;
        for (int j = 1; j <= n; j++) {
            int above = row[j];
            if (*word1 == word2[j - 1]) {
                row[j] = diag;
            } else {
                int best = diag < above ? diag : above;
                row[j] = (best < row[j - 1] ? best : row[j - 1]) + 1;
            }
            diag = above;
        }
    }
    return row[n];
}
