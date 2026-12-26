const KEYS: [&str; 10] = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"];

impl Solution {
    pub fn letter_combinations(digits: String) -> Vec<String> {
        let mut res = Vec::new();
        if !digits.is_empty() {
            Self::extend(digits.as_bytes(), &mut String::with_capacity(digits.len()), &mut res);
        }
        res
    }

    fn extend(digits: &[u8], prefix: &mut String, res: &mut Vec<String>) {
        if prefix.len() == digits.len() {
            res.push(prefix.clone());
            return;
        }
        for c in KEYS[(digits[prefix.len()] - b'0') as usize].chars() {
            prefix.push(c);
            Self::extend(digits, prefix, res);
            prefix.pop();
        }
    }
}
