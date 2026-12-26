static int expand(const char* s, int n, int lo, int hi) {
    while (lo >= 0 && hi < n && s[lo] == s[hi]) {
        lo--;
        hi++;
    }
    return hi - lo - 1;
}

char* longestPalindrome(char* s) {
    int n = strlen(s);
    int start = 0, best = 0;
    for (int i = 0; i < n; i++) {
        int odd = expand(s, n, i, i);
        int even = expand(s, n, i, i + 1);
        int len = odd > even ? odd : even;
        if (len > best) {
            start = i - (len - 1) / 2;
            best = len;
        }
    }
    char* res = malloc(best + 1);
    memcpy(res, s + start, best);
    res[best] = '\0';
    return res;
}
