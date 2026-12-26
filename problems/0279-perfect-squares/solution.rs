impl Solution {
    pub fn num_squares(n: i32) -> i32 {
        let n = n as usize;
        let mut count = vec![0; n + 1];
        for i in 1..=n {
            let mut best = i as i32;
            let mut j = 1;
            while j * j <= i {
                best = best.min(count[i - j * j]);
                j += 1;
            }
            count[i] = best + 1;
        }
        count[n]
    }
}
