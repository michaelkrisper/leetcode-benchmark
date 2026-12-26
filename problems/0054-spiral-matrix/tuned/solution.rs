// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix &Matrix = Matrix { rows: $.len(), cols: $[0].len(), cells: $.concat() }
struct Matrix {
    cells: Vec<i32>,
    rows: usize,
    cols: usize,
}

impl Solution {
    pub fn spiral_order(m: &Matrix) -> Vec<i32> {
        let mut res = Vec::with_capacity(m.cells.len());
        let mut length = [m.cols, m.rows - 1];
        let step = [1, m.cols, usize::MAX, m.cols.wrapping_neg()];
        let mut at = usize::MAX;
        for turn in 0.. {
            let k = length[turn & 1];
            if k == 0 {
                break;
            }
            length[turn & 1] -= 1;
            res.extend((0..k).map(|_| {
                at = at.wrapping_add(step[turn & 3]);
                m.cells[at]
            }));
        }
        res
    }
}
