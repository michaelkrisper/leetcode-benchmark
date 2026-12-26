// @algo Binomial coefficient instead of a table: number of paths = (m+n-2 choose m-1), a few multiplications and divisions
int uniquePaths(int m, int n) {
    int down = (m < n ? m : n) - 1, right = (m < n ? n : m) - 1;
    double paths = 1;  // exact: every intermediate result is an integer below 2^53
    for (int i = 1; i <= down; i++) paths = paths * (right + i) / i;
    return paths;
}
