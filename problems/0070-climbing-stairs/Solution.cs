public class Solution
{
    public int ClimbStairs(int n)
    {
        int prev = 0, cur = 1;
        while (n-- > 0) (prev, cur) = (cur, prev + cur);
        return cur;
    }
}
