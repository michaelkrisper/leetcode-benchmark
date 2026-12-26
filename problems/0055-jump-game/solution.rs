impl Solution {
    pub fn can_jump(nums: Vec<i32>) -> bool {
        let mut farthest = 0;
        for (i, &x) in nums.iter().enumerate() {
            if i > farthest {
                return false;
            }
            farthest = farthest.max(i + x as usize);
        }
        true
    }
}
