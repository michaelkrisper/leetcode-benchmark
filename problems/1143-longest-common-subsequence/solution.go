func longestCommonSubsequence(text1 string, text2 string) int {
	n := len(text2)
	row := make([]int, n+1) // row[j]: result for the current prefix of text1 and text2[:j]
	for i := 0; i < len(text1); i++ {
		diag := 0
		for j := 1; j <= n; j++ {
			up := row[j]
			if text1[i] == text2[j-1] {
				row[j] = diag + 1
			} else {
				row[j] = max(up, row[j-1])
			}
			diag = up
		}
	}
	return row[n]
}
