impl Solution {
    pub fn find_anagrams(s: String, p: String) -> Vec<i32> {
        let (s, m) = (s.as_bytes(), p.len());
        let mut need = [0i32; 26]; // letters of p minus letters in the window
        for c in p.bytes() {
            need[(c - b'a') as usize] += 1;
        }
        let mut missing = m;
        let mut res = Vec::new();
        for i in 0..s.len() {
            let c = (s[i] - b'a') as usize;
            if need[c] > 0 {
                missing -= 1;
            }
            need[c] -= 1;
            if i >= m {
                let old = (s[i - m] - b'a') as usize;
                need[old] += 1;
                if need[old] > 0 {
                    missing += 1;
                }
            }
            if missing == 0 {
                res.push((i + 1 - m) as i32);
            }
        }
        res
    }
}
