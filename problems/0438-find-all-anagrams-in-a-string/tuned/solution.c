// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
int* findAnagrams(char* s, char* p, int* returnSize) {
    int need[128] = {0};  // letters of p minus letters in the window
    int n = strlen(s), m = strlen(p), missing = m, size = 0;
    int* res = malloc((n + 1) * sizeof(int));
    for (int i = 0; i < m; i++) need[(int)p[i]]++;
    for (int i = 0; i < m && i < n; i++) missing -= need[(int)s[i]]-- > 0;
    if (m <= n) size += !missing, res[0] = 0;
    for (int i = m; i < n; i++) {
        missing -= need[(int)s[i]]-- > 0;
        missing += ++need[(int)s[i - m]] > 0;
        res[size] = i - m + 1;
        size += !missing;
    }
    *returnSize = size;
    return res;
}
