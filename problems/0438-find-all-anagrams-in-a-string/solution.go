func findAnagrams(s string, p string) []int {
	need := [26]int{} // letters of p minus letters in the window
	for i := 0; i < len(p); i++ {
		need[p[i]-'a']++
	}
	m, missing := len(p), len(p)
	res := []int{}
	for i := 0; i < len(s); i++ {
		c := s[i] - 'a'
		if need[c] > 0 {
			missing--
		}
		need[c]--
		if i >= m {
			old := s[i-m] - 'a'
			need[old]++
			if need[old] > 0 {
				missing++
			}
		}
		if missing == 0 {
			res = append(res, i-m+1)
		}
	}
	return res
}
