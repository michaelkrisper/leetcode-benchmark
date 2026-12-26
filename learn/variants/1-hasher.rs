use std::collections::HashMap;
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
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut seen: HashMap<i32, i32, BuildHasherDefault<Fast>> = HashMap::with_capacity_and_hasher(nums.len(), Default::default());
        for (i, &x) in nums.iter().enumerate() {
            if let Some(&j) = seen.get(&(target - x)) {
                return vec![j, i as i32];
            }
            seen.insert(x, i as i32);
        }
        vec![]
    }
}
