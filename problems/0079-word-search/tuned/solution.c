// @algo Board as a bit mask in one register: neighbours, matching letters and unvisited cells with a few bit operations (no check of the letter frequencies in advance, it would defeat the benchmark)
// next: cells where letter i can be; at: cells of each letter of the word (8 bits per row)
static bool walk(const uint64_t* at, int i, int last, uint64_t next, uint64_t free) {
    if (i == last) return next;
    for (; next; next &= next - 1) {
        uint64_t cell = next & -next, rest = free ^ cell;
        uint64_t near = (cell << 1 | cell >> 1 | cell << 8 | cell >> 8) & rest & at[i + 1];
        if (near && walk(at, i + 1, last, near, rest)) return true;
    }
    return false;
}

bool exist(char** board, int boardSize, int* boardColSize, char* word) {
    uint64_t cells['z' + 1] = {0}, at[15];
    int n = strlen(word);
    for (int r = 0; r < boardSize; r++) {
        for (int c = 0; c < boardColSize[r]; c++) cells[(int)board[r][c]] |= 1ull << (8 * r + c);
    }
    for (int i = 0; i < n; i++) at[i] = cells[(int)word[i]];
    return walk(at, 0, n - 1, at[0], ~0ull);
}
