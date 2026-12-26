// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
impl Solution {
    pub fn find_anagrams(s: String, p: String) -> Vec<i32> {
        let (s, m) = (s.as_bytes(), p.len());
        if m > s.len() {
            return vec![];
        }
        let mut need = [0i32; 256]; // letters of p minus letters in the window
        for c in p.bytes() {
            need[c as usize] += 1;
        }
        let mut missing = m as i32;
        for &c in &s[..m] {
            missing -= (need[c as usize] > 0) as i32;
            need[c as usize] -= 1;
        }
        let mut res = vec![0; s.len() - m + 2];
        let mut size = (missing == 0) as usize;
        for (i, (&new, &old)) in (1..).zip(s[m..].iter().zip(s)) {
            missing -= (need[new as usize] > 0) as i32;
            need[new as usize] -= 1;
            need[old as usize] += 1;
            missing += (need[old as usize] > 0) as i32;
            res[size] = i;
            size += (missing == 0) as usize;
        }
        res.truncate(size);
        res
    }
}
