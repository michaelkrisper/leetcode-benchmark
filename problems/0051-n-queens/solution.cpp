class Solution {
    void place(int row, int cols, int diag, int anti, vector<int>& queens, vector<vector<string>>& res) {
        int n = queens.size();
        if (row == n) {
            vector<string> board(n, string(n, '.'));
            for (int r = 0; r < n; ++r) board[r][queens[r]] = 'Q';
            res.push_back(std::move(board));
            return;
        }
        int taken = cols | diag | anti;  // columns attacked in this row
        for (int c = 0; c < n; ++c) {
            int bit = 1 << c;
            if (taken & bit) continue;
            queens[row] = c;
            place(row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1, queens, res);
        }
    }

public:
    vector<vector<string>> solveNQueens(int n) {
        vector<vector<string>> res;
        vector<int> queens(n);
        place(0, 0, 0, 0, queens, res);
        return res;
    }
};
