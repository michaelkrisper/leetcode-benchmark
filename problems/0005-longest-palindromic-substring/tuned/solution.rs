// @algo Manacher: uses the symmetry of palindromes already found, linear instead of quadratic
// @in s &str = $
impl Solution {
    pub fn longest_palindrome(s: &str) -> String {
        let t = s.as_bytes();
        let n = t.len();
        let (mut start, mut best) = (0, 0);
        let mut arm = [0usize; 1000]; // matching letters on each side of the center
        for even in 0..2 {
            let (mut l, mut end) = (0, 0); // palindrome that reaches furthest to the right, end is exclusive
            for i in 0..n {
                if 2 * (n - i) - 1 + even <= best {
                    break;
                }
                let mut k = if i < end { arm[l + end - 1 - i + even].min(end - i) } else { 1 - even };
                while i >= k + even && i + k < n && t[i - k - even] == t[i + k] {
                    k += 1;
                }
                arm[i] = k;
                if i + k > end {
                    l = i + 1 - k - even;
                    end = i + k;
                    if end - l > best {
                        best = end - l;
                        start = l;
                    }
                }
            }
        }
        s[start..start + best].to_string()
    }
}
