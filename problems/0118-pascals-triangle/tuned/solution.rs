// @algo All rows in one single array instead of 30 separate ones
// @out = to_rows(&$)
impl Solution {
    /// Row i starts at i * (i + 1) / 2.
    pub fn generate(num_rows: i32) -> Vec<i32> {
        let n = num_rows as usize;
        let mut cells = vec![1; n * (n + 1) / 2];
        let mut rest = &mut cells[..];
        let mut above: &[i32] = &[];
        for i in 1..=n {
            let (row, tail) = rest.split_at_mut(i);
            if i > 2 {
                for ((cell, a), b) in row[1..].iter_mut().zip(above).zip(&above[1..]) {
                    *cell = a + b;
                }
            }
            above = row;
            rest = tail;
        }
        cells
    }
}

fn to_rows(mut cells: &[i32]) -> Vec<Vec<i32>> {
    let mut rows = vec![];
    while !cells.is_empty() {
        let (row, rest) = cells.split_at(rows.len() + 1);
        rows.push(row.to_vec());
        cells = rest;
    }
    rows
}
