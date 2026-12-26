// @algo Two running counters instead of a stack, from both ends in the same loop: the CPU computes both chains in parallel, resets are rare and well predicted
// @in s byte[] = $.getBytes()
class Solution {
    public int longestValidParentheses(byte[] s) {
        int best = 0;
        int start = 0, open = 0; // from the left: unmatched '(' since start
        int end = s.length, closed = 0; // from the right: unmatched ')' before end
        for (int i = 0, j = s.length - 1; j >= 0; i++, j--) {
            open += 1 - 2 * (s[i] & 1);
            if (open < 0) {
                start = i + 1;
                open = 0;
            }
            if (open == 0) best = Math.max(best, i + 1 - start);
            closed += 2 * (s[j] & 1) - 1;
            if (closed < 0) {
                end = j;
                closed = 0;
            }
            if (closed == 0) best = Math.max(best, end - j);
        }
        return best;
    }
}
