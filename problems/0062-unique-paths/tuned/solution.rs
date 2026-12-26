// @algo Binomial coefficient instead of a table: number of paths = (m+n-2 choose m-1), a few multiplications and divisions
impl Solution {
    pub fn unique_paths(m: i32, n: i32) -> i32 {
        let (down, right) = (m.min(n) - 1, m.max(n) - 1);
        // exact: every intermediate result is an integer below 2^53
        (1..=down).fold(1.0, |paths, i| paths * (right + i) as f64 / i as f64) as i32
    }
}
