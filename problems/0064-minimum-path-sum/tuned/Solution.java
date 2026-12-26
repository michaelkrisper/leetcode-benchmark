// @algo Computes two rows at once: within a row every step has to wait for the previous one, two rows side by side keep the CPU busy (four were slower with the JIT)
class Solution {
    private static final int INF = Integer.MAX_VALUE / 2;

    public int minPathSum(int[][] grid) {
        int[] best = new int[grid[0].length]; // cheapest path to each cell of the row above
        Arrays.fill(best, INF);
        best[0] = 0;
        int r = 0;
        for (; r + 2 <= grid.length; r += 2) twoRows(best, grid[r], grid[r + 1]);
        for (; r < grid.length; r++) {
            int[] row = grid[r];
            for (int i = 0, a = INF; i < best.length; i++) best[i] = a = Math.min(a, best[i]) + row[i];
        }
        return best[best.length - 1];
    }

    private static void twoRows(int[] best, int[] r0, int[] r1) {
        int a = INF, b = INF;
        for (int i = 0; i < best.length; i++) {
            a = Math.min(a, best[i]) + r0[i];
            b = Math.min(b, a) + r1[i];
            best[i] = b;
        }
    }
}
