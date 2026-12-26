// @algo Same as the normal solution, but with borrowed data: the compiler turns the loop into SIMD by itself
// @in nums &[i32] = $
impl Solution {
    pub fn single_number(nums: &[i32]) -> i32 {
        nums.iter().fold(0, |acc, x| acc ^ x)
    }
}
