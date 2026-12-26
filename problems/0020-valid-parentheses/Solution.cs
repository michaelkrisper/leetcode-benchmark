public class Solution
{
    public bool IsValid(string s)
    {
        var stack = new Stack<char>();
        foreach (char c in s)
        {
            switch (c)
            {
                case '(': stack.Push(')'); break;
                case '[': stack.Push(']'); break;
                case '{': stack.Push('}'); break;
                default:
                    if (!stack.TryPop(out char want) || want != c) return false;
                    break;
            }
        }
        return stack.Count == 0;
    }
}
