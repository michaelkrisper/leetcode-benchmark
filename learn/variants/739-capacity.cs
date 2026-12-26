public class Solution
{
    public int[] DailyTemperatures(int[] temperatures)
    {
        var res = new int[temperatures.Length];
        var stack = new Stack<int>(temperatures.Length);  // days still waiting for a warmer one
        for (int i = 0; i < temperatures.Length; i++)
        {
            while (stack.Count > 0 && temperatures[stack.Peek()] < temperatures[i])
            {
                int day = stack.Pop();
                res[day] = i - day;
            }
            stack.Push(i);
        }
        return res;
    }
}
