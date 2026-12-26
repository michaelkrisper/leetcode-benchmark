class Solution {
    public boolean exist(char[][] board, String word) {
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[0].length; c++) {
                if (search(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }

    private static boolean search(char[][] board, int r, int c, String word, int k) {
        if (r < 0 || r >= board.length || c < 0 || c >= board[0].length || board[r][c] != word.charAt(k)) return false;
        if (k == word.length() - 1) return true;
        board[r][c] = '#'; // visited
        boolean found = search(board, r, c + 1, word, k + 1) || search(board, r, c - 1, word, k + 1)
            || search(board, r + 1, c, word, k + 1) || search(board, r - 1, c, word, k + 1);
        board[r][c] = word.charAt(k);
        return found;
    }
}
