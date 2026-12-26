impl Solution {
    pub fn daily_temperatures(temperatures: Vec<i32>) -> Vec<i32> {
        let mut res = vec![0; temperatures.len()];
        let mut stack: Vec<usize> = Vec::with_capacity(temperatures.len()); // days still waiting for a warmer one
        for (i, &t) in temperatures.iter().enumerate() {
            while let Some(&day) = stack.last() {
                if temperatures[day] >= t {
                    break;
                }
                res[day] = (i - day) as i32;
                stack.pop();
            }
            stack.push(i);
        }
        res
    }
}
