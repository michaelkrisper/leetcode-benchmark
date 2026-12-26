// @algo Radix sort in three passes of 11 bits instead of a hash set, then one pass
// @in nums &[i32] = $
impl Solution {
    pub fn longest_consecutive(nums: &[i32]) -> i32 {
        if nums.is_empty() {
            return 0;
        }
        let mut count = [[0u32; 2048]; 3];
        let digit = |x: u32, d: usize| (x >> (11 * d) & 2047) as usize;
        let mut from: Vec<u32> = nums.iter().map(|&x| x as u32 ^ 0x8000_0000).collect(); // negative numbers first
        for &x in &from {
            for d in 0..3 {
                count[d][digit(x, d)] += 1;
            }
        }
        let mut to = vec![0; nums.len()];
        for (d, at) in count.iter_mut().enumerate() {
            let mut sum = 0;
            for c in at.iter_mut() {
                sum += std::mem::replace(c, sum);
            }
            for &x in &from {
                let slot = &mut at[digit(x, d)];
                to[*slot as usize] = x;
                *slot += 1;
            }
            std::mem::swap(&mut from, &mut to);
        }
        let (mut run, mut best) = (1, 1);
        for (a, b) in from.iter().zip(&from[1..]) {
            let diff = b - a;
            run = if diff > 1 { 1 } else { run + diff };
            best = best.max(run);
        }
        best as i32
    }
}
