// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out Partitions = toLists($)
typedef unsigned __int128 Row;  // lengths of the pieces, one byte each

typedef struct {
    Row* rows;
    int size;
    const char* s;
} Partitions;

Partitions partition(char* s) {
    static Row rows[1 << 15];  // partitions of all suffixes except the whole string
    int n = strlen(s), total = 1;
    int first[17], count[17];
    unsigned ends[17] = {0};  // ends[i] bit e: s[i..e) is a palindrome
    for (int center = 0; center < 2 * n; center++) {
        for (int l = center / 2, r = (center + 1) / 2; l >= 0 && r < n && s[l] == s[r]; l--, r++) ends[l] |= 2u << r;
    }
    rows[0] = 0;
    first[n] = 0;
    count[n] = 1;
    Partitions res = {NULL, 0, s};
    for (int i = n - 1; i >= 0; i--) {
        count[i] = 0;
        for (unsigned m = ends[i]; m; m &= m - 1) count[i] += count[__builtin_ctz(m)];
        Row* to = rows + total;
        if (i == 0) to = res.rows = malloc(count[0] * sizeof(Row));
        first[i] = total;
        total += count[i];
        for (unsigned m = ends[i]; m; m &= m - 1) {
            int e = __builtin_ctz(m);
            const Row* from = rows + first[e];
            for (int k = 0; k < count[e]; k++) *to++ = from[k] << 8 | (e - i);
        }
    }
    res.size = count[0];
    return res;
}

static char*** toLists(Partitions p, int* size, int** cols) {
    char*** out = malloc(p.size * sizeof(char**));
    *cols = malloc(p.size * sizeof(int));
    for (int i = 0; i < p.size; i++) {
        const unsigned char* len = (const unsigned char*)&p.rows[i];
        int n = 0;
        out[i] = malloc(16 * sizeof(char*));
        for (const char* at = p.s; *at; at += len[n++]) out[i][n] = strndup(at, len[n]);
        (*cols)[i] = n;
    }
    *size = p.size;
    return out;
}
