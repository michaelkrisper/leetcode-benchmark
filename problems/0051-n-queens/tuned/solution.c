// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out Boards = toLists($)
typedef struct {
    char* text;  // all boards one after the other, n rows of n characters each
    int size, n;
} Boards;

static uint64_t found[352];  // 4 bits per row: column of the queen
static int count;

static void place(int n, int row, unsigned cols, unsigned left, unsigned right, uint64_t board) {
    if (row == n) {
        found[count++] = board;
        return;
    }
    for (unsigned free = ((1u << n) - 1) & ~(cols | left | right); free; free &= free - 1) {
        unsigned bit = free & -free;
        place(n, row + 1, cols | bit, (left | bit) << 1, (right | bit) >> 1, board | (uint64_t)__builtin_ctz(bit) << 4 * row);
    }
}

Boards solveNQueens(int n) {
    count = 0;
    for (int c = 0; c < n / 2; c++) place(n, 1, 1 << c, 2 << c, 1 << c >> 1, c);
    int mirrored = count;
    if (n % 2) place(n, 1, 1 << n / 2, 2 << n / 2, 1 << n / 2 >> 1, n / 2);
    Boards res = {malloc((count + mirrored) * n * n + 1), count + mirrored, n};
    memset(res.text, '.', res.size * n * n);
    char* text = res.text;
    for (int i = 0; i < res.size; i++) {
        uint64_t board = found[i < count ? i : i - count];
        for (int r = 0; r < n; r++, board >>= 4, text += n) text[i < count ? board & 15 : n - 1 - (board & 15)] = 'Q';
    }
    return res;
}

static char*** toLists(Boards b, int* size, int** cols) {
    char*** out = malloc((b.size + 1) * sizeof(char**));
    *cols = malloc((b.size + 1) * sizeof(int));
    for (int i = 0; i < b.size; i++) {
        out[i] = malloc(b.n * sizeof(char*));
        for (int r = 0; r < b.n; r++) out[i][r] = strndup(b.text + (i * b.n + r) * b.n, b.n);
        (*cols)[i] = b.n;
    }
    *size = b.size;
    return out;
}
