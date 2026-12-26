class Solution {
    bool search(vector<vector<char>>& board, int r, int c, const string& word, size_t k) {
        if (r < 0 || r >= (int)board.size() || c < 0 || c >= (int)board[0].size() || board[r][c] != word[k]) return false;
        if (k + 1 == word.size()) return true;
        board[r][c] = '#';  // visited
        bool found = search(board, r, c + 1, word, k + 1) || search(board, r, c - 1, word, k + 1) ||
                     search(board, r + 1, c, word, k + 1) || search(board, r - 1, c, word, k + 1);
        board[r][c] = word[k];
        return found;
    }

public:
    bool exist(vector<vector<char>>& board, string word) {
        for (int r = 0; r < (int)board.size(); ++r) {
            for (int c = 0; c < (int)board[0].size(); ++c) {
                if (search(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }
};
