// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 64 Zellen einer Spalte auf einmal
// @in word1 &str = $
// @in word2 &str = $
const WORDS: usize = 8; // 500 letters

impl Solution {
    pub fn min_distance(word1: &str, word2: &str) -> i32 {
        let m = word1.len();
        if m == 0 {
            return word2.len() as i32;
        }
        let (words, top) = (m.div_ceil(64), (m - 1) % 64);
        let mut matches = [[0u64; WORDS]; 26]; // positions of each letter in word1
        for (i, c) in word1.bytes().enumerate() {
            matches[(c - b'a') as usize][i / 64] |= 1 << (i % 64);
        }
        let (mut up, mut down) = ([!0u64; WORDS], [0u64; WORDS]); // cells one more or one less than the cell above
        let mut dist = m as i32;
        for c in word2.bytes() {
            let eq = &matches[(c - b'a') as usize];
            // cells one more or less than their left neighbor
            let (mut right, mut left, mut more, mut less) = (0u64, 0u64, 1, 0);
            for ((&eq, up), down) in eq[..words].iter().zip(&mut up).zip(&mut down) {
                let (diag, e) = (eq | *down, eq | less);
                let same = ((e & *up).wrapping_add(*up) ^ *up) | e;
                right = *down | !(same | *up);
                left = *up & same;
                let (r, l) = (right << 1 | more, left << 1 | less);
                more = right >> 63;
                less = left >> 63;
                *up = l | !(diag | r);
                *down = r & diag;
            }
            dist += (right >> top & 1) as i32 - (left >> top & 1) as i32;
        }
        dist
    }
}
