// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out Words = toStrings($)
typedef struct {
    uint32_t* words;  // four characters each, the first len count
    int size, len;
} Words;

Words letterCombinations(char* digits) {
    static const char KEYS[8][5] = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    Words res = {malloc(256 * sizeof(uint32_t)), 0, strlen(digits)};
    if (!res.len) return res;
    res.words[0] = 0;
    res.size = 1;
    for (int i = 0; i < res.len; i++) {
        const char* keys = KEYS[digits[i] - '2'];
        int n = strlen(keys);
        for (int k = n - 1; k >= 0; k--) {
            uint32_t letter = (uint32_t)keys[k] << 8 * i, *to = res.words + k * res.size;
            for (int j = 0; j < res.size; j++) to[j] = res.words[j] | letter;
        }
        res.size *= n;
    }
    return res;
}

static char** toStrings(Words w, int* size) {
    char** out = malloc((w.size + 1) * sizeof(char*));
    for (int i = 0; i < w.size; i++) out[i] = strndup((char*)&w.words[i], w.len);
    *size = w.size;
    return out;
}
