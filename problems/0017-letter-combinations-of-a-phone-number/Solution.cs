public class Solution
{
    private static readonly string[] Keys = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"];

    public IList<string> LetterCombinations(string digits)
    {
        var res = new List<string>();
        if (digits.Length > 0) Extend(digits, 0, new char[digits.Length], res);
        return res;
    }

    private static void Extend(string digits, int pos, char[] prefix, List<string> res)
    {
        if (pos == digits.Length)
        {
            res.Add(new string(prefix));
            return;
        }
        foreach (char c in Keys[digits[pos] - '0'])
        {
            prefix[pos] = c;
            Extend(digits, pos + 1, prefix, res);
        }
    }
}
