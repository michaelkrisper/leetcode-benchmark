func longestPalindrome(s string) string {
	n := len(s)
	expand := func(lo, hi int) int {
		for lo >= 0 && hi < n && s[lo] == s[hi] {
			lo--
			hi++
		}
		return hi - lo - 1
	}
	start, best := 0, 0
	for i := 0; i < n; i++ {
		l := max(expand(i, i), expand(i, i+1))
		if l > best {
			start = i - (l-1)/2
			best = l
		}
	}
	return s[start : start+best]
}
