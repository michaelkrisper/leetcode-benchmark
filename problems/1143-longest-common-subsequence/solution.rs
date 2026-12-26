impl Solution {
    pub fn longest_common_subsequence(text1: String, text2: String) -> i32 {
        let b = text2.as_bytes();
        let mut row = vec![0; b.len() + 1]; // row[j]: result for the current prefix of text1 and text2[..j]
        for a in text1.bytes() {
            let mut diag = 0;
            for j in 1..row.len() {
                let up = row[j];
                row[j] = if a == b[j - 1] { diag + 1 } else { up.max(row[j - 1]) };
                diag = up;
            }
        }
        row[b.len()]
    }
}
