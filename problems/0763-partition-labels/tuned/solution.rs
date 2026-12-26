// @algo First and last position of each letter in one pass without jumps, then only the at most 26 letters are merged instead of looking at every character again
impl Solution {
    pub fn partition_labels(s: String) -> Vec<i32> {
        let s = s.as_bytes();
        let (mut first, mut last) = ([0; 32], [0; 32]); // first: position + 1, 0 = no such letter
        for (i, (&a, &b)) in s.iter().zip(s.iter().rev()).enumerate() {
            last[a as usize % 32] = i;
            first[b as usize % 32] = s.len() - i;
        }
        let mut starts = [0u64; 8]; // bit i: a letter occurs for the first time at i
        for f in first {
            if f > 0 {
                starts[(f - 1) / 64] |= 1 << ((f - 1) % 64);
            }
        }
        let mut res = Vec::with_capacity(26);
        let (mut from, mut end) = (0, 0);
        for (w, mut m) in starts.into_iter().enumerate() {
            while m > 0 {
                let i = w * 64 + m.trailing_zeros() as usize;
                m &= m - 1;
                if i > end {
                    res.push((i - from) as i32);
                    from = i;
                }
                end = end.max(last[s[i] as usize % 32]);
            }
        }
        res.push((s.len() - from) as i32);
        res
    }
}
