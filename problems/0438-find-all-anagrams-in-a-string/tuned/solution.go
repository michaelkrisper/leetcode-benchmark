// @algo Fixed window with one counter per letter, without data-dependent jumps: comparisons are added as 0 or 1, and every position is written to the result, only its size depends on a hit
// @out []int32 = $

func findAnagrams(s string, p string) []int32 {
	m := len(p)
	if m > len(s) {
		return nil
	}
	var need [256]int32 // letters of p minus letters in the window, sign bit set: one is too many
	for i := range m {
		need[p[i]]++
	}
	missing := int32(m)
	for i := range m {
		need[s[i]]--
		missing -= 1 + need[s[i]]>>31
	}
	res := make([]int32, len(s)-m+2)
	size := 0
	if missing == 0 {
		size = 1
	}
	for i := m; i < len(s); i++ {
		new, old := s[i], s[i-m]
		need[new]--
		missing -= 1 + need[new]>>31
		missing += 1 + (need[old] >> 31)
		need[old]++
		res[size] = int32(i - m + 1)
		if missing == 0 {
			size++
		}
	}
	return res[:size]
}
