function dailyTemperatures(temperatures: number[]): number[] {
    const res: number[] = new Array(temperatures.length).fill(0);
    const stack: number[] = []; // days still waiting for a warmer one
    for (let i = 0; i < temperatures.length; i++) {
        while (stack.length > 0 && temperatures[stack[stack.length - 1]] < temperatures[i]) {
            const day = stack.pop()!;
            res[day] = i - day;
        }
        stack.push(i);
    }
    return res;
}
