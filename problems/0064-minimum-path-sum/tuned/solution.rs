// @algo Computes four rows at once: within a row every step has to wait for the previous one, four rows side by side keep the CPU busy
impl Solution {
    pub fn min_path_sum(grid: Vec<Vec<i32>>) -> i32 {
        const INF: i32 = i32::MAX / 2;
        let n = grid[0].len();
        let mut best = vec![INF; n]; // cheapest path to each cell of the row above
        best[0] = 0;
        let fours = grid.chunks_exact(4);
        let rest = fours.remainder();
        for rows in fours {
            let (r0, r1, r2, r3) = (&rows[0][..n], &rows[1][..n], &rows[2][..n], &rows[3][..n]);
            let (mut a, mut b, mut c, mut d) = (INF, INF, INF, INF);
            for (i, top) in best.iter_mut().enumerate() {
                a = a.min(*top) + r0[i];
                b = b.min(a) + r1[i];
                c = c.min(b) + r2[i];
                d = d.min(c) + r3[i];
                *top = d;
            }
        }
        for row in rest {
            let mut a = INF;
            for (top, cost) in best.iter_mut().zip(row) {
                a = a.min(*top) + cost;
                *top = a;
            }
        }
        best[n - 1]
    }
}
