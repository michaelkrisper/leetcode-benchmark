// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
// @in s &str = $
impl Solution {
    pub fn length_of_longest_substring(s: &str) -> i32 {
        let s = s.as_bytes();
        let mut mark = [0u32; 256]; // mark[c] == id: c occurs in the part of the window checked so far
        let (mut start, mut best, mut id) = (0, 0, 0);
        while start + best < s.len() && best < 95 {
            id += 1;
            let window = &s[start..=start + best];
            let repeated = window.iter().rposition(|&c| std::mem::replace(&mut mark[c as usize], id) == id);
            match repeated {
                None => best += 1,
                Some(i) => start += i + 1,
            }
        }
        best as i32
    }
}
