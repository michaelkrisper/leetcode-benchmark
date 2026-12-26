static const char* const KEYS[] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

static void extend(const char* digits, int n, int pos, char* prefix, char** res, int* count) {
    if (pos == n) {
        char* s = malloc(n + 1);
        memcpy(s, prefix, n);
        s[n] = '\0';
        res[(*count)++] = s;
        return;
    }
    for (const char* c = KEYS[digits[pos] - '0']; *c; c++) {
        prefix[pos] = *c;
        extend(digits, n, pos + 1, prefix, res, count);
    }
}

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
char** letterCombinations(char* digits, int* returnSize) {
    int n = strlen(digits);
    *returnSize = 0;
    if (n == 0) return NULL;
    int total = 1;
    for (int i = 0; i < n; i++) total *= strlen(KEYS[digits[i] - '0']);
    char** res = malloc(total * sizeof(char*));
    char prefix[n];
    extend(digits, n, 0, prefix, res, returnSize);
    return res;
}
