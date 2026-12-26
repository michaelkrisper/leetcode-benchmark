impl Solution {
    pub fn max_product(nums: Vec<i32>) -> i32 {
        let mut best = nums[0];
        let (mut hi, mut lo) = (1, 1); // largest and smallest product of a subarray ending here
        for x in nums {
            if x < 0 {
                std::mem::swap(&mut hi, &mut lo);
            }
            hi = x.max(hi * x);
            lo = x.min(lo * x);
            best = best.max(hi);
        }
        best
    }
}
