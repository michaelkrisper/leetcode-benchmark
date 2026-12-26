// @algo Two running counters instead of a stack, from both ends in the same loop: the CPU computes both chains in parallel, resets are conditional moves
impl Solution {
    pub fn longest_valid_parentheses(s: String) -> i32 {
        let (s, n) = (s.as_bytes(), s.len() as i32);
        let mut best = 0;
        let (mut start, mut open) = (0, 0); // from the left: unmatched '(' since start
        let (mut end, mut closed) = (n, 0); // from the right: unmatched ')' before end
        for ((&a, &b), i) in s.iter().zip(s.iter().rev()).zip(0..) {
            let j = n - 1 - i;
            open += 1 - 2 * (a & 1) as i32;
            start = if open < 0 { i + 1 } else { start };
            open = open.max(0);
            closed += 2 * (b & 1) as i32 - 1;
            end = if closed < 0 { j } else { end };
            closed = closed.max(0);
            best = best.max(if open == 0 { i + 1 - start } else { 0 }).max(if closed == 0 { end - j } else { 0 });
        }
        best
    }
}
