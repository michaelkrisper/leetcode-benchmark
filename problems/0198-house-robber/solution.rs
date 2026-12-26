impl Solution {
    pub fn rob(nums: Vec<i32>) -> i32 {
        let (mut prev, mut cur) = (0, 0); // best loot without and with the last house considered
        for x in nums {
            (prev, cur) = (cur, cur.max(prev + x));
        }
        cur
    }
}
