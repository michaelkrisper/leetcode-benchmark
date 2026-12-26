impl Solution {
    pub fn find_kth_largest(nums: Vec<i32>, mut k: i32) -> i32 {
        let mut counts = [0; 20001]; // values from -10000 to 10000
        for x in nums {
            counts[(x + 10000) as usize] += 1;
        }
        let mut v = 20000;
        while counts[v] < k {
            k -= counts[v];
            v -= 1;
        }
        v as i32 - 10000
    }
}
