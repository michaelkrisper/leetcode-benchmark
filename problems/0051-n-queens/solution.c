typedef struct {
    char*** boards;
    int count, cap;
} Result;

static void place(int n, int row, int cols, int diag, int anti, int* queens, Result* res) {
    if (row == n) {
        char** board = malloc(n * sizeof(char*));
        for (int r = 0; r < n; r++) {
            board[r] = malloc(n + 1);
            memset(board[r], '.', n);
            board[r][queens[r]] = 'Q';
            board[r][n] = '\0';
        }
        if (res->count == res->cap) {
            res->cap *= 2;
            res->boards = realloc(res->boards, res->cap * sizeof(char**));
        }
        res->boards[res->count++] = board;
        return;
    }
    int taken = cols | diag | anti;  // columns attacked in this row
    for (int c = 0; c < n; c++) {
        int bit = 1 << c;
        if (taken & bit) continue;
        queens[row] = c;
        place(n, row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1, queens, res);
    }
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
char*** solveNQueens(int n, int* returnSize, int** returnColumnSizes) {
    Result res = {malloc(16 * sizeof(char**)), 0, 16};
    int queens[n];
    place(n, 0, 0, 0, 0, queens, &res);
    *returnSize = res.count;
    *returnColumnSizes = malloc(res.count * sizeof(int));
    for (int i = 0; i < res.count; i++) (*returnColumnSizes)[i] = n;
    return res.boards;
}
