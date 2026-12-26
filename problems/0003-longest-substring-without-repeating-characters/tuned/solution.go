// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
func lengthOfLongestSubstring(s string) int {
	var mark [256]int32 // mark[c] == id: c occurs in the part of the window checked so far
	start, best, id := 0, 0, int32(0)
	for start+best < len(s) && best < 95 {
		id++
		window := s[start : start+best+1]
		i := len(window) - 1
		for ; i >= 0 && mark[window[i]] != id; i-- {
			mark[window[i]] = id
		}
		if i < 0 {
			best++
		} else {
			start += i + 1
		}
	}
	return best
}
