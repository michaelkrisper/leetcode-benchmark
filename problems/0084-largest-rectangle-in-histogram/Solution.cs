public class Solution
{
    public int LargestRectangleArea(int[] heights)
    {
        int n = heights.Length;
        int best = 0;
        var stack = new Stack<int>();  // indices of bars with increasing height
        for (int i = 0; i <= n; i++)
        {
            int h = i < n ? heights[i] : 0;
            while (stack.Count > 0 && heights[stack.Peek()] >= h)
            {
                int height = heights[stack.Pop()];
                int left = stack.Count > 0 ? stack.Peek() + 1 : 0;
                best = Math.Max(best, height * (i - left));
            }
            stack.Push(i);
        }
        return best;
    }
}
