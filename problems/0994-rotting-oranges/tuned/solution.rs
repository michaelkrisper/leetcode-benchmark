// @algo The whole grid as a bit mask (11 bits per row): a minute is four shifts instead of a queue
impl Solution {
    pub fn oranges_rotting(grid: Vec<Vec<i32>>) -> i32 {
        let (mut fresh, mut rotten) = (0u128, 0u128); // 11 bits per row, the last one stays empty
        for row in grid.iter().rev() {
            let (mut f, mut x) = (0, 0);
            for (c, cell) in row.iter().enumerate() {
                f |= (cell & 1) << c;
                x |= (cell >> 1) << c;
            }
            fresh = fresh << 11 | f as u128;
            rotten = rotten << 11 | x as u128;
        }
        for minutes in 0.. {
            rotten = (rotten << 1 | rotten >> 1 | rotten << 11 | rotten >> 11) & fresh;
            if rotten == 0 {
                return if fresh == 0 { minutes } else { -1 };
            }
            fresh ^= rotten;
        }
        unreachable!()
    }
}
