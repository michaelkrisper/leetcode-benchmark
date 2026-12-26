func generateParenthesis(n int) []string {
	res := []string{}
	prefix := make([]byte, 2*n)
	var extend func(opened, closed int)
	extend = func(opened, closed int) {
		if closed == n {
			res = append(res, string(prefix))
			return
		}
		if opened < n {
			prefix[opened+closed] = '('
			extend(opened+1, closed)
		}
		if closed < opened {
			prefix[opened+closed] = ')'
			extend(opened, closed+1)
		}
	}
	extend(0, 0)
	return res
}
