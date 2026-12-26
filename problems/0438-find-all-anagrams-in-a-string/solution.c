/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* findAnagrams(char* s, char* p, int* returnSize) {
    int need[26] = {0};  // letters of p minus letters in the window
    int m = 0;
    for (; p[m]; m++) need[p[m] - 'a']++;
    int missing = m;
    int* res = malloc(strlen(s) * sizeof(int));
    *returnSize = 0;
    for (int i = 0; s[i]; i++) {
        if (need[s[i] - 'a']-- > 0) missing--;
        if (i >= m && ++need[s[i - m] - 'a'] > 0) missing++;
        if (missing == 0) res[(*returnSize)++] = i - m + 1;
    }
    return res;
}
