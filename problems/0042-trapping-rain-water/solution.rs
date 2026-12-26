impl Solution {
    pub fn trap(height: Vec<i32>) -> i32 {
        let (mut lo, mut hi) = (0, height.len() - 1);
        let (mut max_lo, mut max_hi) = (0, 0);
        let mut water = 0;
        while lo < hi {
            if height[lo] < height[hi] {
                max_lo = max_lo.max(height[lo]);
                water += max_lo - height[lo];
                lo += 1;
            } else {
                max_hi = max_hi.max(height[hi]);
                water += max_hi - height[hi];
                hi -= 1;
            }
        }
        water
    }
}
