use std::collections::HashMap;

impl Solution {
    pub fn top_k_frequent(nums: Vec<i32>, k: i32) -> Vec<i32> {
        let mut counts: HashMap<i32, usize> = HashMap::new();
        for &x in &nums {
            *counts.entry(x).or_insert(0) += 1;
        }
        let mut buckets = vec![Vec::new(); nums.len() + 1]; // values by frequency
        for (x, count) in counts {
            buckets[count].push(x);
        }
        let mut res = Vec::with_capacity(k as usize);
        for bucket in buckets.iter().rev() {
            res.extend_from_slice(bucket);
            if res.len() >= k as usize {
                break;
            }
        }
        res
    }
}
