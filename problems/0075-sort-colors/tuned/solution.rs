// @algo Counts the three values without branches and refills the array instead of swapping elements
impl Solution {
    pub fn sort_colors(nums: &mut Vec<i32>) {
        let (ones, twos) = nums.iter().fold((0, 0), |(ones, twos), x| (ones + (x & 1), twos + (x >> 1)));
        let zeros = nums.len() as i32 - ones - twos;
        for (x, i) in nums.iter_mut().zip(0..) {
            *x = (i >= zeros) as i32 + (i >= zeros + ones) as i32;
        }
    }
}
