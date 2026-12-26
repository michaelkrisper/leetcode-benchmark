impl Solution {
    pub fn min_distance(word1: String, word2: String) -> i32 {
        let b = word2.as_bytes();
        let n = b.len();
        // distances from the current prefix of word1 to all prefixes of word2
        let mut row: Vec<i32> = (0..=n as i32).collect();
        for a in word1.bytes() {
            let mut diag = row[0];
            row[0] += 1;
            for j in 1..=n {
                let above = row[j];
                row[j] = if a == b[j - 1] { diag } else { diag.min(above).min(row[j - 1]) + 1 };
                diag = above;
            }
        }
        row[n]
    }
}
