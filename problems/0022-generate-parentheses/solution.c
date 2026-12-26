static void extend(int n, int opened, int closed, char* prefix, char** res, int* count) {
    if (closed == n) {
        char* s = malloc(2 * n + 1);
        memcpy(s, prefix, 2 * n);
        s[2 * n] = '\0';
        res[(*count)++] = s;
        return;
    }
    if (opened < n) {
        prefix[opened + closed] = '(';
        extend(n, opened + 1, closed, prefix, res, count);
    }
    if (closed < opened) {
        prefix[opened + closed] = ')';
        extend(n, opened, closed + 1, prefix, res, count);
    }
}

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
char** generateParenthesis(int n, int* returnSize) {
    int catalan = 1;
    for (int i = 0; i < n; i++) catalan = catalan * 2 * (2 * i + 1) / (i + 2);
    char** res = malloc(catalan * sizeof(char*));
    char prefix[2 * n];
    *returnSize = 0;
    extend(n, 0, 0, prefix, res, returnSize);
    return res;
}
