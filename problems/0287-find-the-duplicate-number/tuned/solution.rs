// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
// @in nums &[i32] = $
impl Solution {
    pub fn find_duplicate(nums: &[i32]) -> i32 {
        let mut seen = [0u64; 1 << 11]; // bit set, room for values below 2^17
        for &x in nums {
            let (word, bit) = (&mut seen[x as usize / 64 % (1 << 11)], 1 << (x % 64));
            if *word & bit != 0 {
                return x;
            }
            *word |= bit;
        }
        0
    }
}
