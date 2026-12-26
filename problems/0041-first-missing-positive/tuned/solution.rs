// @algo Ticks off existing numbers in a bit set (12 KB, fits into the L1 cache) instead of moving them around; the first free bit is the answer
// @in nums &[i32] = $
impl Solution {
    pub fn first_missing_positive(nums: &[i32]) -> i32 {
        let mut seen = [0u64; 1 << 11]; // bit set, room for values below 2^17
        for &x in nums {
            // too large, zero and negative: the bit after the possible answers
            let x = (x as u32).wrapping_sub(1).min(nums.len() as u32 + 1) as usize;
            seen[x / 64 % (1 << 11)] |= 1 << (x % 64);
        }
        let full = seen.iter().take_while(|&&w| w == !0).count();
        (full * 64) as i32 + seen[full].trailing_ones() as i32 + 1
    }
}
