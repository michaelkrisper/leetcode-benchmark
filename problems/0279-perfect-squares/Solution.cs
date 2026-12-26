public class Solution
{
    public int NumSquares(int n)
    {
        var count = new int[n + 1];
        for (int i = 1; i <= n; i++)
        {
            int best = i;
            for (int j = 1; j * j <= i; j++) best = Math.Min(best, count[i - j * j]);
            count[i] = best + 1;
        }
        return count[n];
    }
}
