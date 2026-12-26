// @algo SIMD: doubles the window width in each pass (maximum of two half windows), 16 short numbers at once
// @in nums &[i16] = $.iter().map(|&x| x as i16).collect::<Vec<_>>()
// @out = $.iter().map(|&x| x as i32).collect::<Vec<_>>()
impl Solution {
    pub fn max_sliding_window(nums: &[i16], k: i32) -> Vec<i16> {
        let k = k as usize;
        let mut best = nums.to_vec(); // maximum of the next width numbers
        let mut width = 1;
        while width < k {
            let step = width.min(k - width);
            // Blocks of at most step numbers do not overlap with the ones they are compared to.
            let block = step.min(1024);
            let n = best.len() - step;
            if block < 16 {
                for i in 0..n {
                    best[i] = best[i].max(best[i + step]);
                }
            } else {
                for start in (0..n).step_by(block) {
                    let (a, b) = best[start..].split_at_mut(step);
                    for (x, &y) in a[..block].iter_mut().zip(&*b) {
                        *x = (*x).max(y);
                    }
                }
            }
            best.truncate(n);
            width += step;
        }
        best
    }
}
