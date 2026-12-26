func searchMatrix(matrix [][]int, target int) bool {
	// from the top right corner: left is smaller, down is larger
	r, c := 0, len(matrix[0])-1
	for r < len(matrix) && c >= 0 {
		x := matrix[r][c]
		if x == target {
			return true
		}
		if x > target {
			c--
		} else {
			r++
		}
	}
	return false
}
