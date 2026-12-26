// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length
// @in s &str = $
// @in wordDict &[String] = $
const SLOTS: usize = 2048;

/// First and last four letters.
fn ends_of(word: &[u8]) -> u64 {
    match (word.first_chunk::<4>(), word.last_chunk::<4>()) {
        (Some(&first), Some(&last)) => (u32::from_le_bytes(first) as u64) << 32 | u32::from_le_bytes(last) as u64,
        _ => u64::from_le_bytes([word[0], word[word.len() / 2], word[word.len() - 1], 0, 0, 0, 0, 0]),
    }
}

fn slot_of(ends: u64, len: usize) -> usize {
    ((ends + len as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15) >> 53) as usize % SLOTS
}

impl Solution {
    pub fn word_break(s: &str, word_dict: &[String]) -> bool {
        let mut heads = [u16::MAX; SLOTS];
        let mut words = Vec::with_capacity(word_dict.len()); // ends and next word with the same hash
        // bit k: a word has length k; s can be split up to k letters before the current end
        let (mut lens, mut behind) = (0u32, 1u32);
        for (w, word) in word_dict.iter().enumerate() {
            let ends = ends_of(word.as_bytes());
            let head = &mut heads[slot_of(ends, word.len())];
            words.push((ends, *head));
            *head = w as u16;
            lens |= 1 << word.len();
        }
        let s = s.as_bytes();
        for end in 1..=s.len() {
            behind <<= 1;
            let mut open = lens & behind;
            while open != 0 && behind & 1 == 0 {
                let len = open.trailing_zeros() as usize;
                open &= open - 1;
                let part = &s[end - len..end];
                let ends = ends_of(part);
                let mut w = heads[slot_of(ends, len)] as usize;
                while let Some(&(e, next)) = words.get(w) {
                    if e == ends && word_dict[w].as_bytes() == part {
                        behind |= 1;
                        break;
                    }
                    w = next as usize;
                }
            }
        }
        behind & 1 == 1
    }
}
