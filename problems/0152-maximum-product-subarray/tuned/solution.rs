// @algo Runs from both ends in one loop: the best product always starts or ends at a border or a zero; no branches
// @in nums &[i32] = $
impl Solution {
    pub fn max_product(nums: &[i32]) -> i32 {
        let (mut left, mut right, mut best) = (0i32, 0i32, nums[0]); // products since the last zero from both ends
        for (&a, &b) in nums.iter().zip(nums.iter().rev()) {
            left = (left + (left == 0) as i32).wrapping_mul(a);
            right = (right + (right == 0) as i32).wrapping_mul(b);
            best = best.max(left).max(right);
        }
        best
    }
}
