/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* partitionLabels(char* s, int* returnSize) {
    int last[26];
    for (int i = 0; s[i]; i++) last[s[i] - 'a'] = i;
    int* res = malloc(26 * sizeof(int));  // every part has at least one letter of its own
    *returnSize = 0;
    int start = 0, end = 0;
    for (int i = 0; s[i]; i++) {
        if (last[s[i] - 'a'] > end) end = last[s[i] - 'a'];
        if (i == end) {
            res[(*returnSize)++] = end - start + 1;
            start = i + 1;
        }
    }
    return res;
}
