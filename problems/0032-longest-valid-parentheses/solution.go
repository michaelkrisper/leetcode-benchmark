func longestValidParentheses(s string) int {
	best := 0
	stack := []int{-1} // indices of unmatched '(' on top of the last unmatched ')'
	for i := 0; i < len(s); i++ {
		if s[i] == '(' {
			stack = append(stack, i)
			continue
		}
		stack = stack[:len(stack)-1]
		if len(stack) == 0 {
			stack = append(stack, i)
		} else {
			best = max(best, i-stack[len(stack)-1])
		}
	}
	return best
}
