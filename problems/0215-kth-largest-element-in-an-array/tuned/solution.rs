// @algo Counting instead of sorting: first 157 coarse classes, then only the class with the result in detail
// @in nums &[i32] = $
impl Solution {
    pub fn find_kth_largest(nums: &[i32], k: i32) -> i32 {
        const LIMIT: i32 = 10_000;
        let (mut classes, mut exact) = ([0; 157], [0; 128]);
        for &x in nums {
            classes[(x + LIMIT) as u32 as usize / 128] += 1;
        }
        let (c, k) = Self::find(&classes, k);
        let least = 128 * c - LIMIT;
        for &x in nums {
            if let Some(n) = exact.get_mut((x - least) as u32 as usize) {
                *n += 1;
            }
        }
        least + Self::find(&exact, k).0
    }

    /// Index of the k-th largest element in the counts, and which one it is there.
    fn find(counts: &[i32], mut k: i32) -> (i32, i32) {
        let mut i = counts.len() - 1;
        while counts[i] < k {
            k -= counts[i];
            i -= 1;
        }
        (i as i32, k)
    }
}
