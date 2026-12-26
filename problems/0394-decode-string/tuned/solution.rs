// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once
// @in s &str = $
fn decoded_length(s: &str) -> usize {
    let (mut open, mut depth) = ([(0, 0); 16], 0);
    let (mut len, mut count) = (0, 0);
    for c in s.bytes() {
        match c {
            b'a'.. => len += 1,
            b'0'..=b'9' => count = 10 * count + (c - b'0') as usize,
            b'[' => {
                open[depth] = (len, count);
                depth += 1;
                count = 0;
            }
            _ => {
                depth -= 1;
                let (start, times) = open[depth];
                len = start + (len - start) * times;
            }
        }
    }
    len
}

impl Solution {
    pub fn decode_string(s: &str) -> String {
        let mut out: Vec<u8> = Vec::with_capacity(decoded_length(s));
        let (mut open, mut depth) = ([(0, 0); 16], 0);
        let mut count = 0;
        for c in s.bytes() {
            match c {
                b'a'.. => out.push(c),
                b'0'..=b'9' => count = 10 * count + (c - b'0') as usize,
                b'[' => {
                    open[depth] = (out.len(), count);
                    depth += 1;
                    count = 0;
                }
                _ => {
                    depth -= 1;
                    let (start, times) = open[depth];
                    let mut have = out.len() - start;
                    let all = have * times;
                    while have < all {
                        let n = have.min(all - have);
                        out.extend_from_within(start..start + n);
                        have += n;
                    }
                }
            }
        }
        // SAFETY: only ASCII letters were pushed
        unsafe { String::from_utf8_unchecked(out) }
    }
}
