// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out = to_lists(&$)
struct Boards {
    text: Vec<u8>, // all boards one after the other, n rows of n characters each
    n: usize,
}

fn to_lists(b: &Boards) -> Vec<Vec<String>> {
    let rows = |board: &[u8]| board.chunks(b.n).map(|r| String::from_utf8_lossy(r).into_owned()).collect();
    b.text.chunks(b.n * b.n).map(rows).collect()
}

/// found: 4 bits per row = column of the queen
fn place(found: &mut Vec<u64>, n: usize, row: usize, cols: u32, left: u32, right: u32, board: u64) {
    if row == n {
        found.push(board);
        return;
    }
    let mut free = ((1 << n) - 1) & !(cols | left | right);
    while free > 0 {
        let bit = free & free.wrapping_neg();
        let queen = (bit.trailing_zeros() as u64) << (4 * row);
        place(found, n, row + 1, cols | bit, (left | bit) << 1, (right | bit) >> 1, board | queen);
        free ^= bit;
    }
}

impl Solution {
    pub fn solve_n_queens(n: i32) -> Boards {
        let n = n as usize;
        let mut found = Vec::with_capacity(352);
        for c in 0..n / 2 {
            place(&mut found, n, 1, 1 << c, 2 << c, 1 << c >> 1, c as u64);
        }
        let mirrored = found.len();
        if n % 2 == 1 {
            place(&mut found, n, 1, 1 << (n / 2), 2 << (n / 2), 1 << (n / 2) >> 1, n as u64 / 2);
        }
        let mut text = vec![b'.'; (found.len() + mirrored) * n * n];
        let (normal, reversed) = text.split_at_mut(found.len() * n * n);
        for (board, text) in found.iter().zip(normal.chunks_exact_mut(n * n)) {
            for (r, row) in text.chunks_exact_mut(n).enumerate() {
                row[(board >> (4 * r) & 15) as usize] = b'Q';
            }
        }
        for (board, text) in found.iter().zip(reversed.chunks_exact_mut(n * n)) {
            for (r, row) in text.chunks_exact_mut(n).enumerate() {
                row[n - 1 - (board >> (4 * r) & 15) as usize] = b'Q';
            }
        }
        Boards { text, n }
    }
}
