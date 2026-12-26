impl Solution {
    pub fn length_of_longest_substring(s: String) -> i32 {
        let mut last = [0usize; 128]; // 1 + last index of each ASCII char = earliest valid window start
        let (mut start, mut best) = (0, 0);
        for (i, &b) in s.as_bytes().iter().enumerate() {
            start = start.max(last[b as usize]);
            last[b as usize] = i + 1;
            best = best.max(i + 1 - start);
        }
        best as i32
    }
}
