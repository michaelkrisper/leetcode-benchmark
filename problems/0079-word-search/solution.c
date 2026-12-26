static bool search(char** board, int m, int n, int r, int c, const char* word) {
    if (r < 0 || r >= m || c < 0 || c >= n || board[r][c] != *word) return false;
    if (word[1] == '\0') return true;
    board[r][c] = '#';  // visited
    bool found = search(board, m, n, r, c + 1, word + 1) || search(board, m, n, r, c - 1, word + 1) ||
                 search(board, m, n, r + 1, c, word + 1) || search(board, m, n, r - 1, c, word + 1);
    board[r][c] = *word;
    return found;
}

bool exist(char** board, int boardSize, int* boardColSize, char* word) {
    for (int r = 0; r < boardSize; r++) {
        for (int c = 0; c < boardColSize[0]; c++) {
            if (search(board, boardSize, boardColSize[0], r, c, word)) return true;
        }
    }
    return false;
}
