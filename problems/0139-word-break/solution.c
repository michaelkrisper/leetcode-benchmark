typedef struct {
    const char* word;  // NULL = empty slot
    int len;
} Slot;

// slot that holds the word, or the empty slot where it belongs
static Slot* find(Slot* table, unsigned mask, const char* word, int len) {
    unsigned h = 2166136261u;
    for (int i = 0; i < len; i++) h = (h ^ (unsigned char)word[i]) * 16777619u;
    h &= mask;
    while (table[h].word && (table[h].len != len || memcmp(table[h].word, word, len) != 0)) h = (h + 1) & mask;
    return &table[h];
}

bool wordBreak(char* s, char** wordDict, int wordDictSize) {
    unsigned cap = 2;
    while (cap < 2u * wordDictSize) cap *= 2;
    Slot* table = calloc(cap, sizeof(Slot));
    int longest = 0;
    for (int i = 0; i < wordDictSize; i++) {
        int len = strlen(wordDict[i]);
        *find(table, cap - 1, wordDict[i], len) = (Slot){wordDict[i], len};
        if (len > longest) longest = len;
    }
    int n = strlen(s);
    bool ok[n + 1];  // ok[i]: the first i letters can be split
    ok[0] = true;
    for (int i = 1; i <= n; i++) {
        ok[i] = false;
        for (int k = 1; k <= i && k <= longest && !ok[i]; k++) {
            ok[i] = ok[i - k] && find(table, cap - 1, s + i - k, k)->word;
        }
    }
    free(table);
    return ok[n];
}
