int longestCommonSubsequence(char* text1, char* text2) {
    int n = strlen(text2);
    int* row = calloc(n + 1, sizeof(int));  // row[j]: result for the current prefix of text1 and text2[:j]
    for (; *text1; text1++) {
        int diag = 0;
        for (int j = 1; j <= n; j++) {
            int up = row[j];
            if (*text1 == text2[j - 1]) row[j] = diag + 1;
            else if (row[j - 1] > up) row[j] = row[j - 1];
            diag = up;
        }
    }
    int res = row[n];
    free(row);
    return res;
}
