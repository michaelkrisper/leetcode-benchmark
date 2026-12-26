// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
impl Solution {
    pub fn min_window(s: String, t: String) -> String {
        let mut need = [0i32; 256]; // letters of t minus letters in the window
        for c in t.bytes() {
            need[c as usize] += 1;
        }
        let bytes = s.as_bytes();
        let mut missing = t.len() as i32;
        let (mut start, mut left, mut best) = (0, 0, s.len() + 1);
        for (right, &c) in bytes.iter().enumerate() {
            missing -= (need[c as usize] > 0) as i32;
            need[c as usize] -= 1;
            let mut remove = |left: &mut usize| {
                let count = &mut need[bytes[*left] as usize];
                *count += 1;
                *left += 1;
                (*count > 0) as i32
            };
            if right + 1 >= best + left {
                missing += remove(&mut left);
            }
            while missing == 0 {
                start = left;
                best = right + 1 - left;
                missing += remove(&mut left);
            }
        }
        if best > s.len() { String::new() } else { s[start..start + best].to_string() }
    }
}
