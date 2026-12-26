// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out = to_lists(&$)
struct Partitions {
    s: String,
    rows: Vec<u128>, // lengths of the pieces, one byte each
}

fn to_lists(p: &Partitions) -> Vec<Vec<String>> {
    let pieces = |row: &u128| {
        let mut rest = p.s.as_str();
        let mut out = vec![];
        for len in row.to_le_bytes().into_iter().take_while(|&len| len > 0) {
            let (piece, others) = rest.split_at(len as usize);
            out.push(piece.to_string());
            rest = others;
        }
        out
    };
    p.rows.iter().map(pieces).collect()
}

impl Solution {
    pub fn partition(s: String) -> Partitions {
        let (n, b) = (s.len(), s.as_bytes());
        let mut ends = [0u32; 17]; // ends[i] bit e: s[i..e) is a palindrome
        for center in 0..2 * n {
            let (mut l, mut r) = (center / 2, center.div_ceil(2));
            while r < n && b[l] == b[r] {
                ends[l] |= 2 << r;
                if l == 0 {
                    break;
                }
                (l, r) = (l - 1, r + 1);
            }
        }
        // partitions of all suffixes, those of suffix i start at first[i]
        let mut rows = Vec::with_capacity(1 << 15);
        rows.push(0u128);
        let mut first = [0; 17];
        let mut count = [0; 17];
        count[n] = 1;
        for i in (0..n).rev() {
            let each = |mut m: u32| {
                std::iter::from_fn(move || {
                    let e = m.trailing_zeros() as usize;
                    m &= m.wrapping_sub(1);
                    (e < 32).then_some(e)
                })
            };
            count[i] = each(ends[i]).map(|e| count[e]).sum();
            first[i] = rows.len();
            if i == 0 {
                let mut res = Vec::with_capacity(count[0]);
                for e in each(ends[0]) {
                    res.extend(rows[first[e]..][..count[e]].iter().map(|row| row << 8 | e as u128));
                }
                return Partitions { s, rows: res };
            }
            rows.resize(first[i] + count[i], 0);
            let (done, mut to) = rows.split_at_mut(first[i]);
            for e in each(ends[i]) {
                let (part, rest) = to.split_at_mut(count[e]);
                for (row, shorter) in part.iter_mut().zip(&done[first[e]..]) {
                    *row = shorter << 8 | (e - i) as u128;
                }
                to = rest;
            }
        }
        unreachable!()
    }
}
