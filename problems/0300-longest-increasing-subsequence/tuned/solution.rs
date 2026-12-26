// @algo Linear SIMD count instead of a binary search: how many ends are smaller than x? 16 comparisons at once and no unpredictable jump
// @in nums &[i32] = $
impl Solution {
    pub fn length_of_lis(nums: &[i32]) -> i32 {
        let mut tails: Vec<i16> = Vec::with_capacity(nums.len()); // tails[k]: smallest end of an increasing subsequence of length k + 1
        for &x in nums {
            let x = x as i16;
            let at = tails.iter().map(|&t| (t < x) as i16).sum::<i16>() as usize;
            if at == tails.len() {
                tails.push(x);
            } else {
                tails[at] = x;
            }
        }
        tails.len() as i32
    }
}
