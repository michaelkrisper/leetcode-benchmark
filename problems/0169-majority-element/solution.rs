impl Solution {
    pub fn majority_element(nums: Vec<i32>) -> i32 {
        let (mut candidate, mut votes) = (0, 0);
        for x in nums {
            if votes == 0 {
                candidate = x;
            }
            votes += if x == candidate { 1 } else { -1 };
        }
        candidate
    }
}
