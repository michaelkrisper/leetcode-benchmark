// @algo Two running counters instead of a stack, from both ends in the same loop: the CPU computes both chains in parallel, resets are conditional moves
func longestValidParentheses(s string) int {
	best := 0
	start, open := 0, 0       // from the left: unmatched '(' since start
	end, closed := len(s), 0 // from the right: unmatched ')' before end
	for i := range len(s) {
		j := len(s) - 1 - i
		open += 1 - 2*int(s[i]&1)
		if open < 0 {
			start = i + 1
		}
		open = max(open, 0)
		if open == 0 {
			best = max(best, i+1-start)
		}
		closed += 2*int(s[j]&1) - 1
		if closed < 0 {
			end = j
		}
		closed = max(closed, 0)
		if closed == 0 {
			best = max(best, end-j)
		}
	}
	return best
}
