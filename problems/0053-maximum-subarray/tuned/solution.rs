// @algo SIMD: 8 strips of the array at once, prefix sums with minimum, maximum and best subarray per strip, combined at the end
// @in nums &[i32] = $
use std::arch::x86_64::*;

impl Solution {
    pub fn max_sub_array(nums: &[i32]) -> i32 {
        let len = nums.len() / 32 * 4; // 8 strips of this length, one per lane
        let (strips, rest) = nums.split_at(8 * len);
        let (mut total, mut lowest, mut res) = (0, 0, i32::MIN);
        if len > 0 {
            // SAFETY: built with target-cpu=native, which has AVX2
            for [sum, low, high, best] in unsafe { Self::strips(strips, len) } {
                res = res.max(best).max(total + high - lowest);
                lowest = lowest.min(total + low);
                total += sum;
            }
        }
        for x in rest {
            total += x;
            res = res.max(total - lowest);
            lowest = lowest.min(total);
        }
        res
    }

    /// Sum, lowest and highest prefix sum and best subarray of each strip.
    #[target_feature(enable = "avx2")]
    unsafe fn strips(nums: &[i32], len: usize) -> [[i32; 4]; 8] {
        let mut sum = _mm256_setzero_si256();
        let (mut low, mut high) = (sum, _mm256_set1_epi32(i32::MIN));
        let mut best = high;
        for i in (0..len).step_by(4) {
            let load = |strip: usize| {
                let at = |s: usize| nums[s * len + i..][..4].as_ptr() as *const __m128i;
                _mm256_loadu2_m128i(at(strip + 4), at(strip))
            };
            let (a, b, c, d) = (load(0), load(1), load(2), load(3));
            let (ab, cd) = (_mm256_unpacklo_epi32(a, b), _mm256_unpacklo_epi32(c, d));
            let (ab2, cd2) = (_mm256_unpackhi_epi32(a, b), _mm256_unpackhi_epi32(c, d));
            for row in [
                _mm256_unpacklo_epi64(ab, cd),
                _mm256_unpackhi_epi64(ab, cd),
                _mm256_unpacklo_epi64(ab2, cd2),
                _mm256_unpackhi_epi64(ab2, cd2),
            ] {
                sum = _mm256_add_epi32(sum, row);
                best = _mm256_max_epi32(best, _mm256_sub_epi32(sum, low));
                low = _mm256_min_epi32(low, sum);
                high = _mm256_max_epi32(high, sum);
            }
        }
        let lanes = [sum, low, high, best].map(|v| std::mem::transmute::<__m256i, [i32; 8]>(v));
        std::array::from_fn(|i| lanes.map(|v| v[i]))
    }
}
