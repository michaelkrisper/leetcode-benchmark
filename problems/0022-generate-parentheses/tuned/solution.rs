// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out = to_strings(&$)
struct Words {
    words: Vec<[u64; 2]>, // 16 characters each, the first len count
    len: usize,
}

fn to_strings(w: &Words) -> Vec<String> {
    let text = |x: &[u64; 2]| x.iter().flat_map(|half| half.to_le_bytes()).take(w.len).map(char::from).collect();
    w.words.iter().map(text).collect()
}

/// A bracket for each of 8 bits, set = opening.
fn brackets(bits: u16) -> u64 {
    let one_per_byte = (bits as u64 & 0xFF) * 0x0101_0101_0101_0101 & 0x8040_2010_0804_0201;
    let open = (one_per_byte + 0x7F7F_7F7F_7F7F_7F7F) >> 7 & 0x0101_0101_0101_0101;
    0x2929_2929_2929_2929 - open // ')' is '(' + 1
}

impl Solution {
    pub fn generate_parenthesis(n: i32) -> Words {
        let len = 2 * n as usize;
        // words by the number of open brackets, bit i: bracket i opens
        let mut words = vec![vec![]; len + 2];
        words[0].push(0u16);
        for p in 0..len {
            let mut next = vec![vec![]; len + 2];
            for (b, to) in next.iter_mut().enumerate().take(len - p) {
                let opened: &[u16] = if b > 0 { &words[b - 1] } else { &[] };
                to.reserve_exact(opened.len() + words[b + 1].len());
                to.extend(opened.iter().map(|w| w | 1 << p));
                to.extend_from_slice(&words[b + 1]);
            }
            words = next;
        }
        Words { words: words[0].iter().map(|&w| [brackets(w), brackets(w >> 8)]).collect(), len }
    }
}
