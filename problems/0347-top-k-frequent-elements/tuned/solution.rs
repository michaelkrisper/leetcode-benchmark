// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
// @in nums &[i32] = $
impl Solution {
    pub fn top_k_frequent(nums: &[i32], k: i32) -> Vec<i32> {
        const LIMIT: i32 = 10_000;
        const STEP: usize = 512;
        let mut freq = [0u32; 2 * LIMIT as usize + 1];
        for x in nums {
            freq[(x + LIMIT) as usize] += 1;
        }
        // k-th largest frequency: first its class, then the exact value
        let (mut classes, mut exact) = ([0; 100_000 / STEP + 1], [0; STEP]);
        for &f in &freq {
            classes[f as usize / STEP] += 1;
        }
        let (c, rest) = Self::find(&classes, k);
        for &f in &freq {
            if let Some(n) = exact.get_mut((f as usize).wrapping_sub(c * STEP)) {
                *n += 1;
            }
        }
        let least = (c * STEP + Self::find(&exact, rest).0) as u32;
        let mut res = vec![0; k as usize + 1];
        let mut n = 0;
        for (v, &f) in (-LIMIT..).zip(&freq) {
            res[n] = v;
            n += (f >= least) as usize;
        }
        res.pop();
        res
    }

    /// Index of the k-th largest element in the counts, and which one it is there.
    fn find(counts: &[i32], mut k: i32) -> (usize, i32) {
        let mut i = counts.len() - 1;
        while counts[i] < k {
            k -= counts[i];
            i -= 1;
        }
        (i, k)
    }
}
