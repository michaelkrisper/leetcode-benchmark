// @algo Guesses a random element and counts it with SIMD: two tries are enough on average, because more than half of the elements are equal
// @in nums &[i32] = $
impl Solution {
    pub fn majority_element(nums: &[i32]) -> i32 {
        let mut random = 1u32;
        loop {
            random = random.wrapping_mul(1664525).wrapping_add(1013904223);
            let x = nums[(random as u64 * nums.len() as u64 >> 32) as usize];
            if nums.iter().map(|&y| (x == y) as u32).sum::<u32>() as usize > nums.len() / 2 {
                return x;
            }
        }
    }
}
