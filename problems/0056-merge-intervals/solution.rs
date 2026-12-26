impl Solution {
    pub fn merge(mut intervals: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        intervals.sort_unstable_by_key(|interval| interval[0]);
        let mut res: Vec<Vec<i32>> = Vec::new();
        for interval in &intervals {
            match res.last_mut() {
                Some(last) if interval[0] <= last[1] => last[1] = last[1].max(interval[1]),
                _ => res.push(vec![interval[0], interval[1]]),
            }
        }
        res
    }
}
