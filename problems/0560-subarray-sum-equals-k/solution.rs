use std::collections::HashMap;

impl Solution {
    pub fn subarray_sum(nums: Vec<i32>, k: i32) -> i32 {
        let mut counts = HashMap::from([(0, 1)]); // how often each prefix sum occurred
        let (mut total, mut res) = (0, 0);
        for x in nums {
            total += x;
            res += counts.get(&(total - k)).unwrap_or(&0);
            *counts.entry(total).or_insert(0) += 1;
        }
        res
    }
}
