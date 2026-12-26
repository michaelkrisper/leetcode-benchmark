// @algo Digits as bytes: one 64-bit addition adds 8 digits, adding 246 per byte makes the carry ripple by itself; one memory block instead of a node per digit
// @in l1 &Digits = to_digits(&$)
// @in l2 &Digits = to_digits(&$)
// @out = to_list(&$)
struct Digits {
    words: Vec<u64>, // 8 digits each, one per byte, lowest first, then zeros
    size: usize,
}

fn to_digits(head: &Option<Box<ListNode>>) -> Digits {
    let vals = lc::values(head);
    let mut words = vec![0; 13];
    for (i, &x) in vals.iter().enumerate() {
        words[i / 8] |= (x as u64) << (i % 8 * 8);
    }
    Digits { words, size: vals.len() }
}

fn to_list(d: &Digits) -> Option<Box<ListNode>> {
    lc::list(&(0..d.size).map(|i| (d.words[i / 8] >> (i % 8 * 8) & 255) as i32).collect::<Vec<_>>())
}

impl Solution {
    pub fn add_two_numbers(l1: &Digits, l2: &Digits) -> Digits {
        const EACH: u64 = 0x0101_0101_0101_0101;
        let mut size = l1.size.max(l2.size);
        let mut carry = 0;
        let add = |(a, b): (&u64, &u64)| {
            // a byte overflows if its sum is at least 10
            let (s, overflow) = (a + b + carry).overflowing_add(246 * EACH);
            carry = overflow as u64;
            s - (s >> 7 & EACH) * 246 // the others are 246 too large
        };
        let words: Vec<u64> = l1.words.iter().zip(&l2.words).map(add).collect();
        size += (words[size / 8] >> (size % 8 * 8) & 1) as usize;
        Digits { words, size }
    }
}
