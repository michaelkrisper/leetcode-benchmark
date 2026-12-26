// @algo Bit-parallel: one machine word computes 64 cells of a row at once with one addition including the carry
enum { WORDS = 16 };  // 1000 letters

int longestCommonSubsequence(char* text1, char* text2) {
    uint64_t match[26][WORDS] = {0};  // positions of each letter in text1
    uint64_t row[WORDS];              // bit i is 0 if the result grows with letter i of text1
    int words = (strlen(text1) + 63) / 64;
    for (int i = 0; text1[i]; i++) match[text1[i] - 'a'][i / 64] |= 1ull << (i & 63);
    memset(row, -1, sizeof row);
    for (; *text2; text2++) {
        const uint64_t* eq = match[*text2 - 'a'];
        unsigned long long carry = 0;
        for (int w = 0; w < words; w++) {
            unsigned long long sum = __builtin_addcll(row[w], row[w] & eq[w], carry, &carry);
            row[w] = sum | (row[w] & ~eq[w]);
        }
    }
    int res = 0;
    for (int w = 0; w < words; w++) res += __builtin_popcountll(~row[w]);
    return res;
}
