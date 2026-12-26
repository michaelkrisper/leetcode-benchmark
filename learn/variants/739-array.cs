public class Solution
{
    public int[] DailyTemperatures(int[] temperatures)
    {
        var res = new int[temperatures.Length];
        var stack = new int[temperatures.Length];
        int size = 0;  // days still waiting for a warmer one
        for (int i = 0; i < temperatures.Length; i++)
        {
            while (size > 0 && temperatures[stack[size - 1]] < temperatures[i])
            {
                int day = stack[--size];
                res[day] = i - day;
            }
            stack[size++] = i;
        }
        return res;
    }
}
