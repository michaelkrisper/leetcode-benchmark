// @algo Board as a bit mask in one register: neighbours, matching letters and unvisited cells with a few bit operations (no check of the letter frequencies in advance, it would defeat the benchmark)
/// next: cells where the current letter can be; at: cells of the letters after it (8 bits per row)
fn walk(at: &[u64], mut next: u64, free: u64) -> bool {
    let Some((following, at)) = at.split_first() else { return next > 0 };
    while next > 0 {
        let cell = next & next.wrapping_neg();
        let rest = free ^ cell;
        let near = (cell << 1 | cell >> 1 | cell << 8 | cell >> 8) & rest & following;
        if near > 0 && walk(at, near, rest) {
            return true;
        }
        next ^= cell;
    }
    false
}

impl Solution {
    pub fn exist(board: Vec<Vec<char>>, word: String) -> bool {
        let mut cells = [0u64; 128];
        for (r, row) in board.iter().enumerate() {
            for (c, &letter) in row.iter().enumerate() {
                cells[letter as usize] |= 1 << (8 * r + c);
            }
        }
        let mut at = [0; 15];
        for (a, letter) in at.iter_mut().zip(word.bytes()) {
            *a = cells[letter as usize];
        }
        walk(&at[1..word.len()], at[0], !0)
    }
}
