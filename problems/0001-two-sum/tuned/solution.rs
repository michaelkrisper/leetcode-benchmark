// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
// @in nums &[i32] = $
const BITS: u32 = 18;
const MAXN: usize = 10_000;

struct Filter {
    mul: u32,
    words: [u32; 1 << (BITS - 5)],
}

impl Filter {
    fn new(mul: u32) -> Self {
        Filter { mul, words: [0; 1 << (BITS - 5)] }
    }

    #[inline(always)]
    fn slot(&self, x: i32) -> (usize, u32) {
        let h = (x as u32).wrapping_mul(self.mul) >> (32 - BITS);
        ((h >> 5) as usize, h & 31)
    }

    #[inline(always)]
    fn add(&mut self, x: i32) {
        let (word, bit) = self.slot(x);
        self.words[word] |= 1 << bit;
    }

    #[inline(always)]
    fn has(&self, x: i32) -> usize {
        let (word, bit) = self.slot(x);
        (self.words[word] >> bit & 1) as usize
    }
}

impl Solution {
    pub fn two_sum(nums: &[i32], target: i32) -> Vec<i32> {
        assert!(nums.len() <= MAXN);
        let mut cand = [0u16; MAXN];
        let (mut m, mut left) = (0, 0);
        let mut first = Filter::new(2654435769);
        for &x in nums {
            first.add(x);
        }
        // branch-free: keep i if the filter may contain its complement
        for (i, &x) in nums.iter().enumerate() {
            cand[m] = i as u16;
            m += first.has(target - x);
        }

        let mut second = Filter::new(3266489917);
        for &i in &cand[..m] {
            second.add(nums[i as usize]);
        }
        for k in 0..m {
            cand[left] = cand[k];
            left += second.has(target - nums[cand[k] as usize]);
        }

        for b in 1..left {
            for a in 0..b {
                if nums[cand[a] as usize] + nums[cand[b] as usize] == target {
                    return vec![cand[a] as i32, cand[b] as i32];
                }
            }
        }
        vec![]
    }
}
