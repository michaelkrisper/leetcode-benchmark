// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
impl Solution {
    pub fn is_valid(s: String) -> bool {
        const START: usize = 1 << 14;
        let mut kinds = [0u8; 2 * START]; // of the open brackets; starts in the middle, bad input can also go down
        let mut top = START;
        let mut bad = false;
        for c in s.bytes() {
            let (kind, closing) = (c >> 4, (c + 1) >> 1 & 1); // same kind for both brackets of a pair
            kinds[top % (2 * START)] = kind;
            bad |= (closing == 1) & (kinds[(top - 1) % (2 * START)] != kind);
            top = top + 1 - 2 * closing as usize;
        }
        !bad && top == START
    }
}
