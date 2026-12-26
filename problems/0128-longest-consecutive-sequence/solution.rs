use std::collections::HashSet;

impl Solution {
    pub fn longest_consecutive(nums: Vec<i32>) -> i32 {
        let seen: HashSet<i32> = nums.into_iter().collect();
        let mut best = 0;
        for &x in &seen {
            // not the start of a run
            if seen.contains(&(x - 1)) {
                continue;
            }
            let mut end = x + 1;
            while seen.contains(&end) {
                end += 1;
            }
            best = best.max(end - x);
        }
        best
    }
}
