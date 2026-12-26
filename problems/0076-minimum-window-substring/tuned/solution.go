// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
func minWindow(s string, t string) string {
	var need [256]int32 // letters of t minus letters in the window
	for i := range len(t) {
		need[t[i]]++
	}
	missing, start, left, best := int32(len(t)), 0, 0, len(s)+1
	for right := range len(s) {
		c := s[right]
		need[c]--
		missing -= 1 + need[c]>>31 // counter not negative now: the letter was missing
		if right-left+1 >= best {
			missing += 1 + need[s[left]]>>31
			need[s[left]]++
			left++
		}
		for missing == 0 {
			start, best = left, right-left+1
			missing += 1 + need[s[left]]>>31
			need[s[left]]++
			left++
		}
	}
	if best > len(s) {
		return ""
	}
	return s[start : start+best]
}
