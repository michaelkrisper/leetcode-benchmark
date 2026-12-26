// @algo All rows in one single array instead of 30 separate ones
// @out int[] = Solution.toRows($)
class Solution {
    /** Row i starts at i * (i + 1) / 2. */
    public int[] generate(int numRows) {
        int[] cells = new int[numRows * (numRows + 1) / 2];
        for (int i = 0, at = 0; i < numRows; at += ++i) {
            cells[at] = cells[at + i] = 1;
            for (int j = at + 1; j < at + i; j++) cells[j] = cells[j - i - 1] + cells[j - i];
        }
        return cells;
    }

    static int[][] toRows(int[] cells) {
        var rows = new ArrayList<int[]>();
        for (int at = 0; at < cells.length; at += rows.size()) {
            rows.add(Arrays.copyOfRange(cells, at, at + rows.size() + 1));
        }
        return rows.toArray(new int[0][]);
    }
}
