impl Solution {
    pub fn num_islands(mut grid: Vec<Vec<char>>) -> i32 {
        let (rows, cols) = (grid.len(), grid[0].len());
        let mut count = 0;
        let mut stack = Vec::new();
        for r in 0..rows {
            for c in 0..cols {
                if grid[r][c] != '1' {
                    continue;
                }
                // sink the whole island
                count += 1;
                grid[r][c] = '0';
                stack.push((r, c));
                while let Some((y, x)) = stack.pop() {
                    // stepping below 0 wraps around and fails the bounds check
                    for (dy, dx) in [(1, 0), (-1, 0), (0, 1), (0, -1)] {
                        let (ny, nx) = (y.wrapping_add_signed(dy), x.wrapping_add_signed(dx));
                        if ny < rows && nx < cols && grid[ny][nx] == '1' {
                            grid[ny][nx] = '0';
                            stack.push((ny, nx));
                        }
                    }
                }
            }
        }
        count
    }
}
