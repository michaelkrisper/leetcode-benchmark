impl Solution {
    pub fn set_zeroes(matrix: &mut Vec<Vec<i32>>) {
        let (m, n) = (matrix.len(), matrix[0].len());
        let first_row = (0..n).any(|j| matrix[0][j] == 0);
        let first_col = (0..m).any(|i| matrix[i][0] == 0);
        // the first row and column mark which columns and rows to clear
        for i in 1..m {
            for j in 1..n {
                if matrix[i][j] == 0 {
                    matrix[i][0] = 0;
                    matrix[0][j] = 0;
                }
            }
        }
        for i in 1..m {
            for j in 1..n {
                if matrix[i][0] == 0 || matrix[0][j] == 0 {
                    matrix[i][j] = 0;
                }
            }
        }
        if first_row {
            matrix[0].fill(0);
        }
        if first_col {
            for i in 0..m {
                matrix[i][0] = 0;
            }
        }
    }
}
