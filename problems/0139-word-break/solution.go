func wordBreak(s string, wordDict []string) bool {
	words := make(map[string]bool, len(wordDict))
	longest := 0
	for _, w := range wordDict {
		words[w] = true
		longest = max(longest, len(w))
	}
	ok := make([]bool, len(s)+1) // ok[i]: the first i letters can be split
	ok[0] = true
	for i := 1; i <= len(s); i++ {
		for k := 1; k <= min(i, longest); k++ {
			if ok[i-k] && words[s[i-k:i]] {
				ok[i] = true
				break
			}
		}
	}
	return ok[len(s)]
}
