class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        var res = new int[n];
        var stack = new int[n]; // days still waiting for a warmer one
        int top = 0;
        for (int i = 0; i < n; i++) {
            while (top > 0 && temperatures[stack[top - 1]] < temperatures[i]) {
                int day = stack[--top];
                res[day] = i - day;
            }
            stack[top++] = i;
        }
        return res;
    }
}
