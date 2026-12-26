impl Solution {
    pub fn search_range(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let first = Self::lower_bound(&nums, target);
        if first == nums.len() || nums[first] != target {
            return vec![-1, -1];
        }
        vec![first as i32, Self::lower_bound(&nums, target + 1) as i32 - 1]
    }

    fn lower_bound(nums: &[i32], target: i32) -> usize {
        let (mut lo, mut hi) = (0, nums.len());
        while lo < hi {
            let mid = (lo + hi) / 2;
            if nums[mid] < target {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        lo
    }
}
