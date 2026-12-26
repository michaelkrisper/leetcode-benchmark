// @algo First and last position of each letter in one pass without jumps, then only the at most 26 letters are merged instead of looking at every character again
int* partitionLabels(char* s, int* returnSize) {
    int first[32] = {0}, last[32], n = strlen(s), size = 0;  // first: position + 1, 0 = no such letter
    uint64_t starts[8] = {0};                                   // bit i: a letter occurs for the first time at i
    for (int i = 0, j = n - 1; j >= 0; i++, j--) {
        last[s[i] & 31] = i;
        first[s[j] & 31] = j + 1;
    }
    for (int c = 1; c <= 26; c++) {
        if (first[c]) starts[(first[c] - 1) / 64] |= 1ull << (first[c] - 1) % 64;
    }
    int *res = malloc(26 * sizeof(int)), from = 0, end = 0;
    for (int w = 0; w < 8; w++) {
        for (uint64_t m = starts[w]; m; m &= m - 1) {
            int i = w * 64 + __builtin_ctzll(m), l = last[s[i] & 31];
            if (i > end) {
                res[size++] = i - from;
                from = i;
            }
            end = l > end ? l : end;
        }
    }
    res[size++] = n - from;
    *returnSize = size;
    return res;
}
