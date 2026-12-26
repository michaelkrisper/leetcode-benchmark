impl Solution {
    pub fn climb_stairs(n: i32) -> i32 {
        let (mut prev, mut cur) = (0, 1);
        for _ in 0..n {
            (prev, cur) = (cur, prev + cur);
        }
        cur
    }
}
