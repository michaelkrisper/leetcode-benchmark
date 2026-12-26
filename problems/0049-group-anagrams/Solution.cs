public class Solution
{
    public IList<IList<string>> GroupAnagrams(string[] strs)
    {
        var groups = new Dictionary<string, IList<string>>();
        foreach (string s in strs)
        {
            char[] letters = s.ToCharArray();
            Array.Sort(letters);
            var key = new string(letters);
            if (!groups.TryGetValue(key, out var group)) groups[key] = group = new List<string>();
            group.Add(s);
        }
        return new List<IList<string>>(groups.Values);
    }
}
