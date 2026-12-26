use std::collections::HashSet;

impl Solution {
    pub fn word_break(s: String, word_dict: Vec<String>) -> bool {
        let words: HashSet<&str> = word_dict.iter().map(|w| w.as_str()).collect();
        let longest = word_dict.iter().map(|w| w.len()).max().unwrap();
        let mut ok = vec![false; s.len() + 1]; // ok[i]: the first i letters can be split
        ok[0] = true;
        for i in 1..=s.len() {
            for k in 1..=i.min(longest) {
                if ok[i - k] && words.contains(&s[i - k..i]) {
                    ok[i] = true;
                    break;
                }
            }
        }
        ok[s.len()]
    }
}
