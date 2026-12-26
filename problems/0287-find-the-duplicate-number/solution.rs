impl Solution {
    pub fn find_duplicate(nums: Vec<i32>) -> i32 {
        // i -> nums[i] is a linked list whose cycle starts at the duplicate
        let next = |i: usize| nums[i] as usize;
        let mut slow = next(0);
        let mut fast = next(slow);
        while slow != fast {
            slow = next(slow);
            fast = next(next(fast));
        }
        slow = 0;
        while slow != fast {
            slow = next(slow);
            fast = next(fast);
        }
        slow as i32
    }
}
