// @algo All reachable sums as a bit set: "+ x" is a shift by x bits, one machine word handles 64 sums at once
// @in nums &[i32] = $
impl Solution {
    pub fn can_partition(nums: &[i32]) -> bool {
        let total: i32 = nums.iter().sum();
        if total % 2 == 1 {
            return false;
        }
        let half = total as usize / 2;
        let mut sums = [0u64; 162]; // bit s + 128: s is a sum of a subset
        sums[2] = 1;
        let mut next = sums;
        let words = half / 64 + 1;
        for &x in nums {
            let (skip, shift) = (x as usize / 64, x as usize % 64);
            let low = &sums[2 - skip..][..words];
            let lower = &sums[1 - skip..][..words];
            for (((to, &same), &a), &b) in next[2..].iter_mut().zip(&sums[2..]).zip(low).zip(lower) {
                *to = same | a << shift | b >> 1 >> (63 - shift);
            }
            std::mem::swap(&mut sums, &mut next);
        }
        sums[2 + half / 64] >> (half % 64) & 1 == 1
    }
}
