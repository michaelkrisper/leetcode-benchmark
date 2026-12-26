use std::collections::VecDeque;

impl Solution {
    pub fn max_sliding_window(nums: Vec<i32>, k: i32) -> Vec<i32> {
        let k = k as usize;
        let mut window: VecDeque<usize> = VecDeque::new(); // indices with decreasing values, the front is the maximum
        let mut res = Vec::with_capacity(nums.len() - k + 1);
        for (i, &x) in nums.iter().enumerate() {
            while window.back().is_some_and(|&j| nums[j] <= x) {
                window.pop_back();
            }
            window.push_back(i);
            if window[0] + k == i {
                window.pop_front();
            }
            if i + 1 >= k {
                res.push(nums[window[0]]);
            }
        }
        res
    }
}
