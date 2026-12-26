func lengthOfLongestSubstring(s string) int {
	var last [128]int // 1 + last index of each ASCII char = earliest valid window start
	start, best := 0, 0
	for i := 0; i < len(s); i++ {
		c := s[i]
		start = max(start, last[c])
		last[c] = i + 1
		best = max(best, i+1-start)
	}
	return best
}
