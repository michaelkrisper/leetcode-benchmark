// @algo Values as a bit set: for each a the mirrored set is shifted and combined with the original, so one step checks 64 (256 with SIMD) values of b at once; triplets one after the other in one array
// @in nums &[i32] = $
// @out = to_lists(&$)
const LIM: i32 = 100_000;
const WORDS: usize = 2 * LIM as usize / 64 + 2;
const BLOCK: usize = 8;

fn to_lists(triplets: &[[i32; 3]]) -> Vec<Vec<i32>> {
    triplets.iter().map(|t| t.to_vec()).collect()
}

impl Solution {
    pub fn three_sum(nums: &[i32]) -> Vec<[i32; 3]> {
        let mut counts = vec![0u8; 2 * LIM as usize + 1]; // of each value, at most 3
        let (mut has, mut mirror) = ([0u64; WORDS + BLOCK], [0u64; WORDS + BLOCK + 2]); // bit v + LIM and bit LIM - v + 64: value v exists
        for &v in nums {
            let (x, y) = ((v + LIM) as usize, (LIM - v + 64) as usize);
            counts[x] = 3.min(counts[x] + 1);
            has[x / 64] |= 1 << (x % 64);
            mirror[y / 64] |= 1 << (y % 64);
        }
        let count = |v: i32| counts[(v + LIM) as usize];
        let mut res = Vec::with_capacity(nums.len() * nums.len() / 6 + nums.len());
        if count(0) == 3 {
            res.push([0, 0, 0]);
        }
        for w in 0..=LIM as usize / 64 {
            let mut m = has[w];
            while m > 0 {
                let a = w as i32 * 64 + m.trailing_zeros() as i32 - LIM;
                m &= m - 1;
                if a >= 0 {
                    break;
                }
                if count(a) > 1 && -2 * a <= LIM && count(-2 * a) > 0 {
                    res.push([a, a, -2 * a]);
                }
                if a % 2 == 0 && count(-a / 2) > 1 {
                    res.push([a, -a / 2, -a / 2]);
                }
                // a < b < c: b exists if bit x = b + LIM is set, c = -a - b if bit x + a + 64 of the mirror is set
                let (low, high) = ((a + 1).max(-LIM - a) + LIM, (-a - 1) / 2 + LIM);
                let (first, last) = (low as usize / 64, high as usize / 64);
                let from = first as i32 * 64 + a + 64;
                let (shift, blocks) = (from % 64, (last - first) / BLOCK + 1);
                let bs = has[first..].chunks_exact(BLOCK).take(blocks);
                for (i, (b, c)) in bs.zip(mirror[from as usize / 64..].windows(BLOCK + 1).step_by(BLOCK)).enumerate() {
                    let mut hits = [0; BLOCK];
                    let mut any = 0;
                    for k in 0..BLOCK {
                        hits[k] = b[k] & (c[k] >> shift | c[k + 1] << 1 << (63 - shift));
                        any |= hits[k];
                    }
                    if any == 0 {
                        continue;
                    }
                    for (k, mut h) in hits.into_iter().enumerate() {
                        while h > 0 {
                            let x = ((first + i * BLOCK + k) * 64) as i32 + h.trailing_zeros() as i32;
                            h &= h - 1;
                            if low <= x && x <= high {
                                res.push([a, x - LIM, LIM - a - x]);
                            }
                        }
                    }
                }
            }
        }
        res
    }
}
