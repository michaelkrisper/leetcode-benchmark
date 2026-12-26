impl Solution {
    pub fn oranges_rotting(mut grid: Vec<Vec<i32>>) -> i32 {
        let (m, n) = (grid.len(), grid[0].len());
        let mut rotten = Vec::new();
        let mut fresh = 0;
        for r in 0..m {
            for c in 0..n {
                match grid[r][c] {
                    2 => rotten.push((r, c)),
                    1 => fresh += 1,
                    _ => {}
                }
            }
        }
        let mut minutes = 0;
        while !rotten.is_empty() && fresh > 0 {
            minutes += 1;
            let mut spread = Vec::new();
            for (r, c) in rotten {
                // 0 - 1 wraps around and fails the bounds check
                for (nr, nc) in [(r + 1, c), (r.wrapping_sub(1), c), (r, c + 1), (r, c.wrapping_sub(1))] {
                    if nr < m && nc < n && grid[nr][nc] == 1 {
                        grid[nr][nc] = 2;
                        fresh -= 1;
                        spread.push((nr, nc));
                    }
                }
            }
            rotten = spread;
        }
        if fresh > 0 { -1 } else { minutes }
    }
}
