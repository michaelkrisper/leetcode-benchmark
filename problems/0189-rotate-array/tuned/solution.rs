// @algo Library function rotate_right: moves whole blocks instead of reversing three times
impl Solution {
    pub fn rotate(nums: &mut Vec<i32>, k: i32) {
        let k = k as usize % nums.len();
        nums.rotate_right(k);
    }
}
