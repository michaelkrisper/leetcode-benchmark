// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
// @in nums &[i32] = $
impl Solution {
    pub fn subarray_sum(nums: &[i32], k: i32) -> i32 {
        let (mut lo, mut hi, mut sum) = (0, 0, 0);
        for x in nums {
            sum += x;
            lo = lo.min(sum);
            hi = hi.max(sum);
        }
        if k.abs() > hi - lo {
            return 0;
        }
        let mut starts = vec![0u16; (hi - lo + k.abs() + 1) as usize]; // at sum + k: earlier prefix sums equal to sum
        let mut sum = (k.min(0) + lo).unsigned_abs() as usize;
        let k = k as isize as usize;
        starts[sum.wrapping_add(k)] = 1;
        let mut res = 0;
        for &x in nums {
            sum = sum.wrapping_add(x as isize as usize);
            res += starts[sum] as i32;
            starts[sum.wrapping_add(k)] += 1;
        }
        res
    }
}
