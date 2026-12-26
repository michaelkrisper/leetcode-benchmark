typedef struct {
    char* key;  // sorted letters; NULL = empty slot
    int group;
} Slot;

static int cmpChar(const void* a, const void* b) {
    return *(const char*)a - *(const char*)b;
}

static unsigned hashString(const char* s) {
    unsigned h = 2166136261u;
    for (; *s; s++) h = (h ^ (unsigned char)*s) * 16777619u;
    return h;
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
char*** groupAnagrams(char** strs, int strsSize, int* returnSize, int** returnColumnSizes) {
    unsigned cap = 2;
    while (cap < 2u * strsSize) cap *= 2;
    Slot* table = calloc(cap, sizeof(Slot));
    char*** res = malloc(strsSize * sizeof(char**));
    int* sizes = malloc(strsSize * sizeof(int));
    int count = 0;
    for (int i = 0; i < strsSize; i++) {
        char* key = strdup(strs[i]);
        qsort(key, strlen(key), 1, cmpChar);
        unsigned h = hashString(key) & (cap - 1);
        while (table[h].key && strcmp(table[h].key, key) != 0) h = (h + 1) & (cap - 1);
        if (table[h].key) {
            free(key);
        } else {
            table[h].key = key;
            table[h].group = count;
            res[count] = NULL;
            sizes[count++] = 0;
        }
        int g = table[h].group;
        int n = sizes[g]++;
        if ((n & (n - 1)) == 0) res[g] = realloc(res[g], (n ? 2 * n : 1) * sizeof(char*));  // full at powers of two
        res[g][n] = strdup(strs[i]);
    }
    for (unsigned h = 0; h < cap; h++) free(table[h].key);
    free(table);
    *returnSize = count;
    *returnColumnSizes = sizes;
    return res;
}
