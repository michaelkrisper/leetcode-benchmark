impl Solution {
    pub fn longest_palindrome(s: String) -> String {
        let b = s.as_bytes();
        let n = b.len() as i32;
        let expand = |mut lo: i32, mut hi: i32| -> i32 {
            while lo >= 0 && hi < n && b[lo as usize] == b[hi as usize] {
                lo -= 1;
                hi += 1;
            }
            hi - lo - 1
        };
        let (mut start, mut best) = (0, 0);
        for i in 0..n {
            let len = expand(i, i).max(expand(i, i + 1));
            if len > best {
                start = i - (len - 1) / 2;
                best = len;
            }
        }
        s[start as usize..(start + best) as usize].to_string()
    }
}
