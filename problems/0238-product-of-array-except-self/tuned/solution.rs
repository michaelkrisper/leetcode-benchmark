// @algo Two runs towards each other in one loop: the CPU computes the product chains from the left and from the right in parallel, then both run to the end
// @in nums &[i32] = $
impl Solution {
    pub fn product_except_self(nums: &[i32]) -> Vec<i32> {
        let n = nums.len();
        let mut res = vec![1; n];
        // products of all numbers before i and after the mirrored position
        let (mut left, mut right) = (1i32, 1i32);
        for i in 0..n {
            let j = n - 1 - i;
            res[i] *= left;
            res[j] *= right;
            left = left.wrapping_mul(nums[i]);
            right = right.wrapping_mul(nums[j]);
        }
        res
    }
}
