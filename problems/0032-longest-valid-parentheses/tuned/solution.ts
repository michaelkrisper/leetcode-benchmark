// @algo Two running counters instead of a stack, from both ends in the same loop: the CPU computes both chains in parallel, resets are rare and well predicted
function longestValidParentheses(s: string): number {
    let best = 0;
    let start = 0, open = 0; // from the left: unmatched '(' since start
    let end = s.length, closed = 0; // from the right: unmatched ')' before end
    for (let i = 0, j = s.length - 1; j >= 0; i++, j--) {
        open += 1 - 2 * (s.charCodeAt(i) & 1);
        if (open < 0) {
            start = i + 1;
            open = 0;
        }
        if (open === 0 && i + 1 - start > best) best = i + 1 - start;
        closed += 2 * (s.charCodeAt(j) & 1) - 1;
        if (closed < 0) {
            end = j;
            closed = 0;
        }
        if (closed === 0 && end - j > best) best = end - j;
    }
    return best;
}
