impl Solution {
    pub fn decode_string(s: String) -> String {
        let mut out = Vec::new();
        let mut open_groups = Vec::new(); // (start in out, repeat count)
        let mut count = 0;
        for c in s.bytes() {
            match c {
                b'0'..=b'9' => count = 10 * count + (c - b'0') as usize,
                b'[' => {
                    open_groups.push((out.len(), count));
                    count = 0;
                }
                b']' => {
                    let (start, times) = open_groups.pop().unwrap();
                    let end = out.len();
                    for _ in 1..times {
                        out.extend_from_within(start..end);
                    }
                }
                _ => out.push(c),
            }
        }
        String::from_utf8(out).unwrap()
    }
}
