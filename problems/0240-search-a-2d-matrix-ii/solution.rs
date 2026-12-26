impl Solution {
    pub fn search_matrix(matrix: Vec<Vec<i32>>, target: i32) -> bool {
        // from the top right corner: left is smaller, down is larger
        let (mut r, mut c) = (0, matrix[0].len()); // c is one past the current column
        while r < matrix.len() && c > 0 {
            let x = matrix[r][c - 1];
            if x == target {
                return true;
            }
            if x > target {
                c -= 1;
            } else {
                r += 1;
            }
        }
        false
    }
}
