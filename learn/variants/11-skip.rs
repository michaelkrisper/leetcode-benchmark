impl Solution {
    pub fn max_area(height: Vec<i32>) -> i32 {
        let (mut lo, mut hi) = (0, height.len() - 1);
        let mut best = 0;
        while lo < hi {
            let width = (hi - lo) as i32;
            let h = height[lo].min(height[hi]);
            best = best.max(h * width);
            while lo < hi && height[lo] <= h {
                lo += 1;
            }
            while lo < hi && height[hi] <= h {
                hi -= 1;
            }
        }
        best
    }
}
