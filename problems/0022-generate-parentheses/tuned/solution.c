// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out Words = toStrings($)
#include <immintrin.h>

enum { MAXWORDS = 1430 };

typedef struct {
    char (*words)[16];  // the first len characters count
    int size, len;
} Words;

Words generateParenthesis(int n) {
    static uint16_t words[2][10][MAXWORDS];  // [length % 2][open brackets], bit i: bracket i opens
    int size[2][10] = {{1}};
    words[0][0][0] = 0;
    for (int p = 0; p < 2 * n; p++) {
        int now = p % 2, next = 1 - now;
        for (int b = 0; b <= n; b++) {
            bool possible = b < 2 * n - p;
            int opened = possible && b > 0 ? size[now][b - 1] : 0, closed = possible ? size[now][b + 1] : 0;
            uint16_t *to = words[next][b], *from = b > 0 ? words[now][b - 1] : NULL;
            for (int i = 0; i < opened; i++) to[i] = from[i] | 1 << p;
            memcpy(to + opened, words[now][b + 1], closed * sizeof *to);
            size[next][b] = opened + closed;
        }
    }
    Words res = {malloc(size[0][0] * 16), size[0][0], 2 * n};
    for (int i = 0; i < res.size; i++) {
        uint64_t text[2];
        for (int k = 0; k < 2; k++) {  // ')' is '(' + 1
            text[k] = 0x2929292929292929 - _pdep_u64(words[0][0][i] >> 8 * k, 0x0101010101010101);
        }
        memcpy(res.words[i], text, 16);
    }
    return res;
}

static char** toStrings(Words w, int* size) {
    char** out = malloc(w.size * sizeof(char*));
    for (int i = 0; i < w.size; i++) out[i] = strndup(w.words[i], w.len);
    *size = w.size;
    return out;
}
