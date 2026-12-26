// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
// @in s &str = $
// @in p &str = $
impl Solution {
    pub fn is_match(s: &str, p: &str) -> bool {
        let mut letters = [0u32; 256];
        let (mut any, mut star, mut bit) = (0, 0, 1u32); // bit j: part j of the pattern (a letter with its star)
        for c in p.bytes() {
            match c {
                b'*' => {
                    star |= bit >> 1;
                    continue;
                }
                b'.' => any |= bit,
                _ => letters[c as usize] |= bit,
            }
            bit <<= 1;
        }
        // Starred parts can be skipped: adding star carries a set bit through all following starred parts.
        let skip = |state: u32| state | (((state & star) + star) ^ star);
        let mut state = skip(1);
        for c in s.bytes() {
            let hit = state & (letters[c as usize] | any);
            state = skip((hit & star) | (hit & !star) << 1);
        }
        state & bit != 0
    }
}
