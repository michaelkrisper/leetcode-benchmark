// @algo Binomial coefficient instead of a table: number of paths = (m+n-2 choose m-1), a few multiplications and divisions
public class Solution
{
    public int UniquePaths(int m, int n)
    {
        int down = Math.Min(m, n) - 1, right = Math.Max(m, n) - 1;
        double paths = 1; // exact: every intermediate result is an integer below 2^53
        for (int i = 1; i <= down; i++) paths = paths * (right + i) / i;
        return (int)paths;
    }
}
