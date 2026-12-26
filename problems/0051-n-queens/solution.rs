impl Solution {
    pub fn solve_n_queens(n: i32) -> Vec<Vec<String>> {
        let mut res = Vec::new();
        Self::place(0, 0, 0, 0, &mut vec![0; n as usize], &mut res);
        res
    }

    fn place(row: usize, cols: u32, diag: u32, anti: u32, queens: &mut Vec<usize>, res: &mut Vec<Vec<String>>) {
        let n = queens.len();
        if row == n {
            res.push(queens.iter().map(|&c| ".".repeat(c) + "Q" + &".".repeat(n - 1 - c)).collect());
            return;
        }
        let taken = cols | diag | anti; // columns attacked in this row
        for c in 0..n {
            let bit = 1 << c;
            if taken & bit != 0 {
                continue;
            }
            queens[row] = c;
            Self::place(row + 1, cols | bit, (diag | bit) << 1, (anti | bit) >> 1, queens, res);
        }
    }
}
