// @algo Counts the letters of a word with SIMD in one register (26 counters of 8 bits) and looks the counts up in a flat hash table; the groups are stored one after the other in one array
// @out = to_lists(&$)
use std::arch::x86_64::*;

const SLOTS: usize = 1 << 15;

struct Groups {
    strs: Vec<String>, // all groups one after the other
    ends: Vec<usize>,  // end of each group
}

fn to_lists(g: &Groups) -> Vec<Vec<String>> {
    let mut start = 0;
    let list = |&end| g.strs[std::mem::replace(&mut start, end)..end].to_vec();
    g.ends.iter().map(list).collect()
}

#[repr(align(64))]
struct Aligned([u8; 64]);

static ONE: Aligned = {
    let mut a = [0; 64];
    a[31] = 1;
    Aligned(a)
};

/// Number of a, b, c, ... in 8 bits each.
#[target_feature(enable = "avx2")]
fn count(s: &str) -> [u64; 4] {
    let mut sum = _mm256_setzero_si256();
    for c in s.bytes() {
        let one: &[u8] = &ONE.0[(31 + b'a' - c) as usize % 32..];
        // SAFETY: at least 32 of the 64 bytes are left
        sum = _mm256_add_epi8(sum, unsafe { _mm256_loadu_si256(one.as_ptr() as *const __m256i) });
    }
    // SAFETY: same size
    unsafe { std::mem::transmute(sum) }
}

impl Solution {
    pub fn group_anagrams(strs: Vec<String>) -> Groups {
        let mut table = vec![0u16; SLOTS]; // number of the group + 1
        let mut counts: Vec<[u64; 4]> = Vec::with_capacity(strs.len());
        let mut starts = vec![0; strs.len() + 1];
        let mut group = Vec::with_capacity(strs.len());
        for s in &strs {
            // SAFETY: built with target-cpu=native, which has AVX2
            let sum = unsafe { count(s) };
            let hash = sum[0]
                .wrapping_mul(0x9E37_79B9_7F4A_7C15)
                .wrapping_add(sum[1].wrapping_mul(0xC2B2_AE3D_27D4_EB4F))
                .wrapping_add(sum[2].wrapping_mul(0x1656_67B1_9E37_79F9))
                .wrapping_add(sum[3].wrapping_mul(0xD6E8_FEB8_6659_FD93));
            let mut slot = (hash >> 49) as usize;
            let g = loop {
                match table[slot] {
                    0 => {
                        counts.push(sum);
                        table[slot] = counts.len() as u16;
                        break counts.len() - 1;
                    }
                    g if counts[g as usize - 1] == sum => break g as usize - 1,
                    _ => slot = (slot + 1) % SLOTS,
                }
            };
            group.push(g as u16);
            starts[g + 1] += 1;
        }
        starts.truncate(counts.len() + 1);
        for g in 1..starts.len() {
            starts[g] += starts[g - 1];
        }
        let ends = starts[1..].to_vec();
        let mut res = vec![String::new(); strs.len()];
        for (s, g) in strs.into_iter().zip(group) {
            res[starts[g as usize]] = s;
            starts[g as usize] += 1;
        }
        Groups { strs: res, ends }
    }
}
