// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length
enum { SLOTS = 2048 };

typedef struct {
    uint64_t ends;  // first and last four letters
    int len;
    int next;  // next word with the same hash
} Word;

static uint64_t endsOf(const char* p, int len) {
    if (len < 4) return p[0] | p[len / 2] << 8 | p[len - 1] << 16;
    uint32_t first, last;
    memcpy(&first, p, 4);
    memcpy(&last, p + len - 4, 4);
    return (uint64_t)first << 32 | last;
}

static int slotOf(uint64_t ends, int len) { return (ends + len) * 0x9E3779B97F4A7C15 >> 53; }

bool wordBreak(char* s, char** wordDict, int wordDictSize) {
    short heads[SLOTS];
    Word words[1000];
    unsigned lens = 0, behind = 1;  // bit k: a word has length k; s can be split up to k letters before the current end
    int n = strlen(s);
    memset(heads, -1, sizeof heads);
    for (int w = 0; w < wordDictSize; w++) {
        int len = strlen(wordDict[w]);
        uint64_t ends = endsOf(wordDict[w], len);
        short* head = &heads[slotOf(ends, len)];
        words[w] = (Word){ends, len, *head};
        *head = w;
        lens |= 1u << len;
    }
    for (int end = 1; end <= n; end++) {
        behind <<= 1;
        for (unsigned open = lens & behind; open; open &= open - 1) {
            int len = __builtin_ctz(open);
            const char* part = s + end - len;
            uint64_t ends = endsOf(part, len);
            int w = heads[slotOf(ends, len)];
            while (w >= 0 && !(words[w].ends == ends && words[w].len == len && memcmp(wordDict[w], part, len) == 0)) w = words[w].next;
            if (w >= 0) {
                behind |= 1;
                break;
            }
        }
    }
    return behind & 1;
}
