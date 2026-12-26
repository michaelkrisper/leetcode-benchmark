// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 64 Zellen einer Spalte auf einmal
enum { WORDS = 8 };  // 500 letters

int minDistance(char* word1, char* word2) {
    int m = strlen(word1), words = (m + 63) / 64, top = (m - 1) & 63, dist = m;
    if (m == 0) return strlen(word2);
    uint64_t match[26][WORDS] = {0};  // positions of each letter in word1
    uint64_t up[WORDS], down[WORDS];  // cells one more or one less than the cell above
    for (int i = 0; i < m; i++) match[word1[i] - 'a'][i / 64] |= 1ull << (i & 63);
    for (int w = 0; w < words; w++) {
        up[w] = -1;
        down[w] = 0;
    }
    for (; *word2; word2++) {
        const uint64_t* eq = match[*word2 - 'a'];
        uint64_t right = 0, left = 0, more = 1, less = 0;  // cells one more or less than their left neighbor
        for (int w = 0; w < words; w++) {
            uint64_t diag = eq[w] | down[w], e = eq[w] | less;
            uint64_t same = (((e & up[w]) + up[w]) ^ up[w]) | e;
            right = down[w] | ~(same | up[w]);
            left = up[w] & same;
            uint64_t r = right << 1 | more, l = left << 1 | less;
            more = right >> 63;
            less = left >> 63;
            up[w] = l | ~(diag | r);
            down[w] = r & diag;
        }
        dist += (int)(right >> top & 1) - (int)(left >> top & 1);
    }
    return dist;
}
