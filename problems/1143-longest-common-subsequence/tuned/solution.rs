// @algo Bit-parallel: one machine word computes 64 cells of a row at once with one addition including the carry
// @in text1 &str = $
// @in text2 &str = $
const WORDS: usize = 16; // 1000 letters

impl Solution {
    pub fn longest_common_subsequence(text1: &str, text2: &str) -> i32 {
        let mut matches = [[0u64; WORDS]; 26]; // positions of each letter in text1
        for (i, c) in text1.bytes().enumerate() {
            matches[(c - b'a') as usize][i / 64] |= 1 << (i % 64);
        }
        let mut row = [!0u64; WORDS]; // bit i is 0 if the result grows with letter i of text1
        let row = &mut row[..text1.len().div_ceil(64)];
        for c in text2.bytes() {
            let mut carry = false;
            for (v, &eq) in row.iter_mut().zip(&matches[(c - b'a') as usize]) {
                let (sum, over1) = v.overflowing_add(*v & eq);
                let (sum, over2) = sum.overflowing_add(carry as u64);
                carry = over1 | over2;
                *v = sum | (*v & !eq);
            }
        }
        row.iter().map(|v| v.count_zeros() as i32).sum()
    }
}
