// @algo Binomial coefficient instead of a table: number of paths = (m+n-2 choose m-1), a few multiplications and divisions
class Solution {
    public int uniquePaths(int m, int n) {
        int down = Math.min(m, n) - 1, right = Math.max(m, n) - 1;
        double paths = 1; // exact: every intermediate result is an integer below 2^53
        for (int i = 1; i <= down; i++) paths = paths * (right + i) / i;
        return (int) paths;
    }
}
