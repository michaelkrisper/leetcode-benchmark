class Solution {
    public List<List<String>> solveNQueens(int n) {
        var res = new ArrayList<List<String>>();
        place(0, 0, 0, 0, new int[n], res);
        return res;
    }

    private static void place(int row, int cols, int diag, int anti, int[] queens, List<List<String>> res) {
        int n = queens.length;
        if (row == n) {
            var board = new ArrayList<String>(n);
            for (int queen : queens) {
                var line = new char[n];
                Arrays.fill(line, '.');
                line[queen] = 'Q';
                board.add(new String(line));
            }
            res.add(board);
            return;
        }
        int taken = cols | diag | anti; // columns attacked in this row
        for (int c = 0; c < n; c++) {
            int bit = 1 << c;
            if ((taken & bit) != 0) continue;
            queens[row] = c;
            place(row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1, queens, res);
        }
    }
}
