use std::collections::HashSet;
use std::hash::{BuildHasherDefault, Hasher};

/// Multiply and rotate: enough for integers, far cheaper than the default SipHash.
#[derive(Default)]
struct Fast(u64);

impl Hasher for Fast {
    fn write(&mut self, _: &[u8]) { unimplemented!() }
    fn write_i32(&mut self, x: i32) { self.0 = (x as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15).rotate_left(26); }
    fn finish(&self) -> u64 { self.0 }
}

impl Solution {
    pub fn longest_consecutive(nums: Vec<i32>) -> i32 {
        let seen: HashSet<i32, BuildHasherDefault<Fast>> = nums.into_iter().collect();
        let mut best = 0;
        for &x in &seen {
            // not the start of a run
            if seen.contains(&(x - 1)) {
                continue;
            }
            let mut end = x + 1;
            while seen.contains(&end) {
                end += 1;
            }
            best = best.max(end - x);
        }
        best
    }
}
