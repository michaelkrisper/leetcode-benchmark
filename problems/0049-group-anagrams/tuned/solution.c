// @algo Counts the letters of a word with SIMD in one register (26 counters of 8 bits) and looks the counts up in a flat hash table; the groups are stored one after the other in one array
// @out Groups = toLists($)
enum { MAXN = 10000, SLOTS = 1 << 15 };

typedef unsigned char Counts __attribute__((vector_size(32)));  // number of a, b, c, ...

typedef struct {
    char** strs;  // all groups one after the other
    int* ends;    // end of each group, same memory block
    int size;
} Groups;

Groups groupAnagrams(char** strs, int strsSize) {
    static const _Alignas(64) unsigned char ONE[64] = {[31] = 1};
    static uint16_t table[SLOTS], group[MAXN];  // table: number of the group + 1
    static Counts counts[MAXN];
    int starts[MAXN + 1] = {0};
    Groups res = {malloc(strsSize * (sizeof(char*) + sizeof(int)))};
    res.ends = (int*)(res.strs + strsSize);
    memset(table, 0, sizeof table);
    for (int i = 0; i < strsSize; i++) {
        Counts sum = {0};
        for (const char* p = strs[i]; *p; p++) {
            Counts one;
            memcpy(&one, ONE + 31 + 'a' - *p, sizeof one);
            sum += one;
        }
        uint64_t w[4];
        memcpy(w, &sum, sizeof w);
        unsigned slot = (w[0] * 0x9E3779B97F4A7C15 + w[1] * 0xC2B2AE3D27D4EB4F + w[2] * 0x165667B19E3779F9 + w[3] * 0xD6E8FEB86659FD93) >> 49;
        while (table[slot] && memcmp(&counts[table[slot] - 1], &sum, sizeof sum)) slot = (slot + 1) % SLOTS;
        if (!table[slot]) {
            counts[res.size] = sum;
            table[slot] = ++res.size;
        }
        group[i] = table[slot] - 1;
        starts[group[i] + 1]++;
    }
    for (int g = 0; g < res.size; g++) res.ends[g] = starts[g + 1] += starts[g];
    for (int i = 0; i < strsSize; i++) res.strs[starts[group[i]]++] = strs[i];
    return res;
}

static char*** toLists(Groups g, int* size, int** cols) {
    char*** lists = malloc(g.size * sizeof(char**));
    *cols = malloc(g.size * sizeof(int));
    for (int i = 0, start = 0; i < g.size; start = g.ends[i++]) {
        int n = (*cols)[i] = g.ends[i] - start;
        lists[i] = malloc(n * sizeof(char*));
        for (int j = 0; j < n; j++) lists[i][j] = strdup(g.strs[start + j]);
    }
    *size = g.size;
    return lists;
}
