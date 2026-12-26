impl Solution {
    pub fn spiral_order(matrix: Vec<Vec<i32>>) -> Vec<i32> {
        let (mut top, mut bottom, mut left, mut right) = (0, matrix.len(), 0, matrix[0].len());
        let mut res = Vec::with_capacity(bottom * right);
        while top < bottom && left < right {
            for c in left..right {
                res.push(matrix[top][c]);
            }
            top += 1;
            right -= 1;
            for r in top..bottom {
                res.push(matrix[r][right]);
            }
            if top < bottom {
                bottom -= 1;
                for c in (left..right).rev() {
                    res.push(matrix[bottom][c]);
                }
            }
            if left < right {
                for r in (top..bottom).rev() {
                    res.push(matrix[r][left]);
                }
                left += 1;
            }
        }
        res
    }
}
