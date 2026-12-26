impl Solution {
    pub fn search(nums: Vec<i32>, target: i32) -> i32 {
        let (mut lo, mut hi) = (0, nums.len());
        while lo < hi {
            let mid = (lo + hi) / 2;
            let x = nums[mid];
            if x == target {
                return mid as i32;
            }
            // is the left part sorted?
            if nums[lo] <= x {
                if nums[lo] <= target && target < x {
                    hi = mid;
                } else {
                    lo = mid + 1;
                }
            } else if x < target && target <= nums[hi - 1] {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        -1
    }
}
