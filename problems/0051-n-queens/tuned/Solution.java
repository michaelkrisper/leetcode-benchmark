// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out Solution.Boards = $.toLists()
class Solution {
    /** All boards one after the other, n rows of n characters each. */
    record Boards(byte[] text, int n) {
        List<List<String>> toLists() {
            var out = new ArrayList<List<String>>();
            for (int i = 0; i < text.length; i += n) {
                if (i % (n * n) == 0) out.add(new ArrayList<>());
                out.getLast().add(new String(text, i, n));
            }
            return out;
        }
    }

    private static final long[] FOUND = new long[352]; // 4 bits per row: column of the queen

    public Boards solveNQueens(int n) {
        int count = 0;
        for (int c = 0; c < n / 2; c++) count = place(count, n, 1, 1 << c, 2 << c, 1 << c >> 1, c);
        int mirrored = count;
        if (n % 2 == 1) count = place(count, n, 1, 1 << n / 2, 2 << n / 2, 1 << n / 2 >> 1, n / 2);
        byte[] text = new byte[(count + mirrored) * n * n];
        Arrays.fill(text, (byte) '.');
        for (int i = 0, at = 0; i < count + mirrored; i++) {
            long board = FOUND[i < count ? i : i - count];
            for (int r = 0; r < n; r++, board >>= 4, at += n) {
                int col = (int) board & 15;
                text[at + (i < count ? col : n - 1 - col)] = 'Q';
            }
        }
        return new Boards(text, n);
    }

    private static int place(int count, int n, int row, int cols, int left, int right, long board) {
        if (row == n) {
            FOUND[count] = board;
            return count + 1;
        }
        for (int free = (1 << n) - 1 & ~(cols | left | right); free != 0; free &= free - 1) {
            int bit = free & -free;
            long queen = (long) Integer.numberOfTrailingZeros(bit) << 4 * row;
            count = place(count, n, row + 1, cols | bit, (left | bit) << 1, (right | bit) >> 1, board | queen);
        }
        return count;
    }
}
