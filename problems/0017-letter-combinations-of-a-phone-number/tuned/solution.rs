// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out = to_strings(&$)
struct Words {
    words: Vec<u32>, // four characters each, the first len count
    len: usize,
}

fn to_strings(w: &Words) -> Vec<String> {
    w.words.iter().map(|x| String::from_utf8_lossy(&x.to_le_bytes()[..w.len]).into_owned()).collect()
}

const KEYS: [&[u8]; 8] = [b"abc", b"def", b"ghi", b"jkl", b"mno", b"pqrs", b"tuv", b"wxyz"];

impl Solution {
    pub fn letter_combinations(digits: String) -> Words {
        let mut words = Vec::with_capacity(256);
        words.resize(!digits.is_empty() as usize, 0);
        for (i, d) in digits.bytes().enumerate() {
            let (keys, n) = (KEYS[(d - b'2') as usize], words.len());
            for &key in &keys[1..] {
                words.extend_from_within(..n);
                let at = words.len() - n;
                words[at..].iter_mut().for_each(|w| *w |= (key as u32) << (8 * i));
            }
            words[..n].iter_mut().for_each(|w| *w |= (keys[0] as u32) << (8 * i));
        }
        Words { words, len: digits.len() }
    }
}
