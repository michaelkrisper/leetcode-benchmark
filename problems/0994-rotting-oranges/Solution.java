class Solution {
    private static final int[][] DIRS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int orangesRotting(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        var rotten = new ArrayList<int[]>();
        int fresh = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 2) rotten.add(new int[] {r, c});
                else if (grid[r][c] == 1) fresh++;
            }
        }
        int minutes = 0;
        while (!rotten.isEmpty() && fresh > 0) {
            minutes++;
            var spread = new ArrayList<int[]>();
            for (var cell : rotten) {
                for (var d : DIRS) {
                    int r = cell[0] + d[0], c = cell[1] + d[1];
                    if (r >= 0 && r < m && c >= 0 && c < n && grid[r][c] == 1) {
                        grid[r][c] = 2;
                        fresh--;
                        spread.add(new int[] {r, c});
                    }
                }
            }
            rotten = spread;
        }
        return fresh > 0 ? -1 : minutes;
    }
}
