impl Solution {
    pub fn search_matrix(matrix: Vec<Vec<i32>>, target: i32) -> bool {
        let n = matrix[0].len();
        let (mut lo, mut hi) = (0, matrix.len() * n);
        while lo < hi {
            let mid = (lo + hi) / 2;
            let x = matrix[mid / n][mid % n];
            if x == target {
                return true;
            }
            if x < target {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        false
    }
}
