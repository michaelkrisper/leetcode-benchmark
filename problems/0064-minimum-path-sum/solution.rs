impl Solution {
    pub fn min_path_sum(grid: Vec<Vec<i32>>) -> i32 {
        let n = grid[0].len();
        let mut cost = vec![i32::MAX; n];
        cost[0] = 0;
        for row in &grid {
            cost[0] += row[0];
            for j in 1..n {
                cost[j] = cost[j].min(cost[j - 1]) + row[j];
            }
        }
        cost[n - 1]
    }
}
