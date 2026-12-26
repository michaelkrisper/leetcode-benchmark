public class Solution
{
    public string DecodeString(string s)
    {
        var result = new StringBuilder();
        var openGroups = new Stack<(int Start, int Times)>();
        int count = 0;
        foreach (char c in s)
        {
            if (char.IsDigit(c))
            {
                count = 10 * count + (c - '0');
            }
            else if (c == '[')
            {
                openGroups.Push((result.Length, count));
                count = 0;
            }
            else if (c == ']')
            {
                var (start, times) = openGroups.Pop();
                string group = result.ToString(start, result.Length - start);
                for (int i = 1; i < times; i++) result.Append(group);
            }
            else
            {
                result.Append(c);
            }
        }
        return result.ToString();
    }
}
