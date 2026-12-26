func minDistance(word1 string, word2 string) int {
	n := len(word2)
	row := make([]int, n+1) // distances from the current prefix of word1 to all prefixes of word2
	for j := range row {
		row[j] = j
	}
	for i := 0; i < len(word1); i++ {
		diag := row[0]
		row[0]++
		for j := 1; j <= n; j++ {
			above := row[j]
			if word1[i] == word2[j-1] {
				row[j] = diag
			} else {
				row[j] = min(diag, above, row[j-1]) + 1
			}
			diag = above
		}
	}
	return row[n]
}
