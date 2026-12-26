public class Solution
{
    public int LongestValidParentheses(string s)
    {
        int best = 0;
        var stack = new Stack<int>();  // indices of unmatched '(' on top of the last unmatched ')'
        stack.Push(-1);
        for (int i = 0; i < s.Length; i++)
        {
            if (s[i] == '(')
            {
                stack.Push(i);
                continue;
            }
            stack.Pop();
            if (stack.Count == 0)
            {
                stack.Push(i);
            }
            else
            {
                best = Math.Max(best, i - stack.Peek());
            }
        }
        return best;
    }
}
