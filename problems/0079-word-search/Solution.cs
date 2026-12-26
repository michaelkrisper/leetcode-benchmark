public class Solution
{
    public bool Exist(char[][] board, string word)
    {
        for (int r = 0; r < board.Length; r++)
        {
            for (int c = 0; c < board[0].Length; c++)
            {
                if (Search(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }

    private static bool Search(char[][] board, int r, int c, string word, int k)
    {
        if (r < 0 || r >= board.Length || c < 0 || c >= board[0].Length || board[r][c] != word[k]) return false;
        if (k == word.Length - 1) return true;
        board[r][c] = '#';  // visited
        bool found = Search(board, r, c + 1, word, k + 1) || Search(board, r, c - 1, word, k + 1)
            || Search(board, r + 1, c, word, k + 1) || Search(board, r - 1, c, word, k + 1);
        board[r][c] = word[k];
        return found;
    }
}
