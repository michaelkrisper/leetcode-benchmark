// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @in candidates &[i32] = $
// @out = to_lists(&$)
#[derive(Clone, Copy, Default)]
struct Combo {
    size: u8,
    vals: [i8; 23],
}

fn to_lists(combos: &[Combo]) -> Vec<Vec<i32>> {
    combos.iter().map(|c| c.vals[..c.size as usize].iter().map(|&x| x as i32).collect()).collect()
}

struct Search {
    reach: [u64; 64], // reach[c]: bit s = s is a sum of candidates >= c
    res: Vec<Combo>,
}

impl Search {
    fn extend(&mut self, mut path: Combo, mut candidates: u64, left: u32) {
        let at = path.size as usize % 23;
        path.size += 1;
        while candidates > 0 {
            let c = candidates.trailing_zeros();
            let reach = self.reach[c as usize % 64];
            if reach >> left & 1 == 0 {
                return;
            }
            if reach >> (left - c) & 1 == 1 {
                path.vals[at] = c as i8;
                if left == c {
                    self.res.push(path);
                } else {
                    self.extend(path, candidates, left - c);
                }
            }
            candidates &= candidates - 1;
        }
    }
}

impl Solution {
    pub fn combination_sum(candidates: &[i32], target: i32) -> Vec<Combo> {
        let set = candidates.iter().fold(0u64, |set, c| set | 1 << c) & ((2 << target) - 1);
        let mut search = Search { reach: [0; 64], res: Vec::with_capacity(150) };
        let mut sums = 1u64;
        for c in (2..=target).rev().filter(|c| set >> c & 1 == 1) {
            let mut s = c;
            while s <= target {
                sums |= sums << s;
                s *= 2;
            }
            search.reach[c as usize] = sums;
        }
        search.extend(Combo::default(), set, target as u32);
        search.res
    }
}
