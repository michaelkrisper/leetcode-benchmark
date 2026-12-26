func searchMatrix(matrix [][]int, target int) bool {
	n := len(matrix[0])
	lo, hi := 0, len(matrix)*n
	for lo < hi {
		mid := lo + (hi-lo)/2
		x := matrix[mid/n][mid%n]
		if x == target {
			return true
		}
		if x < target {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	return false
}
