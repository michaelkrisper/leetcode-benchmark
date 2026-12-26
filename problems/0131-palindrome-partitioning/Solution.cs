public class Solution
{
    public IList<IList<string>> Partition(string s)
    {
        int n = s.Length;
        var pal = new bool[n, n];
        for (int i = n - 1; i >= 0; i--)
        {
            for (int j = i; j < n; j++) pal[i, j] = s[i] == s[j] && (j - i < 2 || pal[i + 1, j - 1]);
        }
        var res = new List<IList<string>>();
        Extend(s, pal, 0, new List<string>(), res);
        return res;
    }

    private static void Extend(string s, bool[,] pal, int start, List<string> path, List<IList<string>> res)
    {
        if (start == s.Length)
        {
            res.Add(new List<string>(path));
            return;
        }
        for (int end = start; end < s.Length; end++)
        {
            if (!pal[start, end]) continue;
            path.Add(s.Substring(start, end + 1 - start));
            Extend(s, pal, end + 1, path, res);
            path.RemoveAt(path.Count - 1);
        }
    }
}
