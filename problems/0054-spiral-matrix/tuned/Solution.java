// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix Solution.Grid = Solution.toGrid($)
// @out int[] = $
class Solution {
    record Grid(int[] cells, int rows, int cols) {}

    public int[] spiralOrder(Grid m) {
        int[] cells = m.cells, res = new int[cells.length];
        int along = m.cols, down = m.rows - 1, at = -1, n = 0;
        for (int d = 1; along > 0; d = -d) {
            for (int end = n + along; n < end; n++) res[n] = cells[at += d];
            along--;
            if (down == 0) break;
            for (int end = n + down, step = d * m.cols; n < end; n++) res[n] = cells[at += step];
            down--;
        }
        return res;
    }

    static Grid toGrid(int[][] rows) {
        return new Grid(Arrays.stream(rows).flatMapToInt(Arrays::stream).toArray(), rows.length, rows[0].length);
    }
}
