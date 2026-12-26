impl Solution {
    pub fn min_window(s: String, t: String) -> String {
        let text = s.as_bytes();
        let mut need = [0i32; 128];
        for c in t.bytes() {
            need[c as usize] += 1;
        }
        let mut missing = t.len();
        let (mut start, mut best) = (0, usize::MAX);
        let mut left = 0;
        for (right, &c) in text.iter().enumerate() {
            if need[c as usize] > 0 {
                missing -= 1;
            }
            need[c as usize] -= 1;
            while missing == 0 {
                if right + 1 - left < best {
                    start = left;
                    best = right + 1 - left;
                }
                let d = text[left] as usize;
                need[d] += 1;
                if need[d] > 0 {
                    missing += 1;
                }
                left += 1;
            }
        }
        if best == usize::MAX { String::new() } else { s[start..start + best].to_string() }
    }
}
