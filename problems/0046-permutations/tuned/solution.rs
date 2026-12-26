// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @in nums &[i32] = $
// @out = to_lists(&$)
struct Rows {
    rows: Vec<u64>, // eight i8 each, the first len count
    len: usize,
}

fn to_lists(r: &Rows) -> Vec<Vec<i32>> {
    r.rows.iter().map(|row| row.to_le_bytes()[..r.len].iter().map(|&b| b as i8 as i32).collect()).collect()
}

impl Solution {
    pub fn permute(nums: &[i32]) -> Rows {
        let mut rows = Vec::with_capacity((1..=nums.len()).product());
        rows.push(0u64);
        for (k, &num) in nums.iter().enumerate() {
            let size = rows.len();
            let insert = |row: u64, at: usize| {
                let before = (1 << (8 * at)) - 1;
                (row & before) | (row & !before) << 8 | (num as u8 as u64) << (8 * at)
            };
            rows.resize(size * (k + 1), 0);
            let (first, others) = rows.split_at_mut(size);
            for (at, part) in (1..).zip(others.chunks_exact_mut(size)) {
                for (to, &row) in part.iter_mut().zip(&*first) {
                    *to = insert(row, at);
                }
            }
            first.iter_mut().for_each(|row| *row = insert(*row, 0));
        }
        Rows { rows, len: nums.len() }
    }
}
