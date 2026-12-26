impl Solution {
    pub fn sort_colors(nums: &mut Vec<i32>) {
        let (mut lo, mut i, mut hi) = (0, 0, nums.len()); // zeros before lo, twos from hi on
        while i < hi {
            match nums[i] {
                0 => {
                    nums.swap(i, lo);
                    lo += 1;
                    i += 1;
                }
                2 => {
                    hi -= 1;
                    nums.swap(i, hi);
                }
                _ => i += 1,
            }
        }
    }
}
