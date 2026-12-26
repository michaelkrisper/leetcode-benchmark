// @algo Board as a bit mask in one register: neighbours, matching letters and unvisited cells with a few bit operations (no check of the letter frequencies in advance, it would defeat the benchmark)
class Solution {
    public boolean exist(char[][] board, String word) {
        long[] cells = new long[128], at = new long[word.length()]; // at: cells of each letter of the word, 8 bits per row
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[r].length; c++) cells[board[r][c]] |= 1L << 8 * r + c;
        }
        for (int i = 0; i < at.length; i++) at[i] = cells[word.charAt(i)];
        return walk(at, 0, at[0], -1L);
    }

    /** next: cells where letter i can be. */
    private static boolean walk(long[] at, int i, long next, long free) {
        if (++i == at.length) return next != 0;
        for (; next != 0; next &= next - 1) {
            long cell = next & -next, rest = free ^ cell;
            long near = (cell << 1 | cell >>> 1 | cell << 8 | cell >>> 8) & rest & at[i];
            if (near != 0 && walk(at, i, near, rest)) return true;
        }
        return false;
    }
}
