// @algo Binomial coefficient instead of a table: number of paths = (m+n-2 choose m-1), a few multiplications and divisions
func uniquePaths(m int, n int) int {
	down, right := min(m, n)-1, max(m, n)-1
	paths := 1.0 // exact: every intermediate result is an integer below 2^53
	for i := 1; i <= down; i++ {
		paths = paths * float64(right+i) / float64(i)
	}
	return int(paths)
}
