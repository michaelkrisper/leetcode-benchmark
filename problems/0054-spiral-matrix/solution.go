func spiralOrder(matrix [][]int) []int {
	top, bottom, left, right := 0, len(matrix), 0, len(matrix[0])
	res := make([]int, 0, bottom*right)
	for top < bottom && left < right {
		for c := left; c < right; c++ {
			res = append(res, matrix[top][c])
		}
		top++
		right--
		for r := top; r < bottom; r++ {
			res = append(res, matrix[r][right])
		}
		if top < bottom {
			bottom--
			for c := right - 1; c >= left; c-- {
				res = append(res, matrix[bottom][c])
			}
		}
		if left < right {
			for r := bottom - 1; r >= top; r-- {
				res = append(res, matrix[r][left])
			}
			left++
		}
	}
	return res
}
