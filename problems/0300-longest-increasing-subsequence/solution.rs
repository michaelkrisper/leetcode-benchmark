impl Solution {
    pub fn length_of_lis(nums: Vec<i32>) -> i32 {
        let mut tails: Vec<i32> = Vec::new(); // tails[i] = smallest end of an increasing subsequence of length i + 1
        for x in nums {
            let (mut lo, mut hi) = (0, tails.len());
            while lo < hi {
                let mid = (lo + hi) / 2;
                if tails[mid] < x {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            if lo == tails.len() {
                tails.push(x);
            } else {
                tails[lo] = x;
            }
        }
        tails.len() as i32
    }
}
