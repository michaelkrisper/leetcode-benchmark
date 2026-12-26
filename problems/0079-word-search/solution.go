func exist(board [][]byte, word string) bool {
	m, n := len(board), len(board[0])
	var search func(r, c, k int) bool
	search = func(r, c, k int) bool {
		if r < 0 || r >= m || c < 0 || c >= n || board[r][c] != word[k] {
			return false
		}
		if k == len(word)-1 {
			return true
		}
		board[r][c] = '#' // visited
		found := search(r, c+1, k+1) || search(r, c-1, k+1) || search(r+1, c, k+1) || search(r-1, c, k+1)
		board[r][c] = word[k]
		return found
	}
	for r := 0; r < m; r++ {
		for c := 0; c < n; c++ {
			if search(r, c, 0) {
				return true
			}
		}
	}
	return false
}
