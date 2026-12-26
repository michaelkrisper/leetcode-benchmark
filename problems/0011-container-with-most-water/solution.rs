impl Solution {
    pub fn max_area(height: Vec<i32>) -> i32 {
        let (mut lo, mut hi) = (0, height.len() - 1);
        let mut best = 0;
        while lo < hi {
            let width = (hi - lo) as i32;
            let (left, right) = (height[lo], height[hi]);
            if left < right {
                best = best.max(left * width);
                lo += 1;
            } else {
                best = best.max(right * width);
                hi -= 1;
            }
        }
        best
    }
}
