// @algo Two running counters instead of a stack, from both ends in the same loop: the CPU computes both chains in parallel, resets are conditional moves
class Solution {
public:
    int longestValidParentheses(string_view s) {
        int n = s.size(), best = 0;
        int start = 0, open = 0;  // from the left: unmatched '(' since start
        int end = n, closed = 0;  // from the right: unmatched ')' before end
        for (int i = 0, j = n - 1; j >= 0; ++i, --j) {
            open += 1 - 2 * (s[i] & 1);
            start = open < 0 ? i + 1 : start;
            open = max(open, 0);
            closed += 2 * (s[j] & 1) - 1;
            end = closed < 0 ? j : end;
            closed = max(closed, 0);
            best = max({best, open == 0 ? i + 1 - start : 0, closed == 0 ? end - j : 0});
        }
        return best;
    }
};
