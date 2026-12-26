impl Solution {
    pub fn jump(nums: Vec<i32>) -> i32 {
        let (mut jumps, mut end, mut farthest) = (0, 0, 0);
        for i in 0..nums.len() - 1 {
            farthest = farthest.max(i + nums[i] as usize);
            // everything reachable with the current number of jumps is seen
            if i == end {
                jumps += 1;
                end = farthest;
            }
        }
        jumps
    }
}
