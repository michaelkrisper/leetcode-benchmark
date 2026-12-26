public class Solution
{
    public IList<string> GenerateParenthesis(int n)
    {
        var res = new List<string>();
        Extend(n, 0, 0, new char[2 * n], res);
        return res;
    }

    private static void Extend(int n, int opened, int closed, char[] prefix, List<string> res)
    {
        if (closed == n)
        {
            res.Add(new string(prefix));
            return;
        }
        if (opened < n)
        {
            prefix[opened + closed] = '(';
            Extend(n, opened + 1, closed, prefix, res);
        }
        if (closed < opened)
        {
            prefix[opened + closed] = ')';
            Extend(n, opened, closed + 1, prefix, res);
        }
    }
}
