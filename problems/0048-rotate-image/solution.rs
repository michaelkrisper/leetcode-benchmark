impl Solution {
    pub fn rotate(matrix: &mut Vec<Vec<i32>>) {
        // transpose, then mirror every row
        for i in 0..matrix.len() {
            for j in 0..i {
                let t = matrix[i][j];
                matrix[i][j] = matrix[j][i];
                matrix[j][i] = t;
            }
        }
        for row in matrix.iter_mut() {
            row.reverse();
        }
    }
}
