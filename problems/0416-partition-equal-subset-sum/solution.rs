impl Solution {
    pub fn can_partition(nums: Vec<i32>) -> bool {
        let total: i32 = nums.iter().sum();
        if total % 2 != 0 {
            return false;
        }
        let half = total as usize / 2;
        let mut possible = vec![false; half + 1]; // sums of subsets of the numbers so far
        possible[0] = true;
        for x in nums {
            let x = x as usize;
            for s in (x..=half).rev() {
                possible[s] |= possible[s - x];
            }
        }
        possible[half]
    }
}
