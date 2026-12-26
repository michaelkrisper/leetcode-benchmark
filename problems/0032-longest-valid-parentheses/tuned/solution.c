// @algo Two running counters instead of a stack, from both ends in the same loop: the CPU computes both chains in parallel, resets are conditional moves
int longestValidParentheses(char* s) {
    int n = strlen(s), best = 0;
    int start = 0, open = 0;  // from the left: unmatched '(' since start
    int end = n, closed = 0;  // from the right: unmatched ')' before end
    for (int i = 0, j = n - 1; j >= 0; i++, j--) {
        open += 1 - 2 * (s[i] & 1);
        start = open < 0 ? i + 1 : start;
        open = open < 0 ? 0 : open;
        int left = open == 0 ? i + 1 - start : 0;
        closed += 2 * (s[j] & 1) - 1;
        end = closed < 0 ? j : end;
        closed = closed < 0 ? 0 : closed;
        int right = closed == 0 ? end - j : 0;
        left = left > right ? left : right;
        best = left > best ? left : best;
    }
    return best;
}
