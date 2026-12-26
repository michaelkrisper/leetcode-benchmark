impl Solution {
    pub fn first_missing_positive(mut nums: Vec<i32>) -> i32 {
        let n = nums.len();
        // put every value 1..n at index value - 1
        for i in 0..n {
            while nums[i] > 0 && nums[i] <= n as i32 {
                let j = nums[i] as usize - 1;
                if nums[j] == nums[i] {
                    break;
                }
                nums.swap(i, j);
            }
        }
        for i in 0..n {
            if nums[i] != i as i32 + 1 {
                return i as i32 + 1;
            }
        }
        n as i32 + 1
    }
}
