impl Solution {
    pub fn top_k_frequent(nums: Vec<i32>, k: i32) -> Vec<i32> {
        let mut counts = [0usize; 20001]; // values from -10000 to 10000
        for &x in &nums {
            counts[(x + 10000) as usize] += 1;
        }
        let mut buckets = vec![Vec::new(); nums.len() + 1]; // values by frequency
        for (x, &count) in (-10000..).zip(&counts) {
            if count > 0 {
                buckets[count].push(x);
            }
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
