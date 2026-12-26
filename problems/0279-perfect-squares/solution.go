func numSquares(n int) int {
	count := make([]int, n+1)
	for i := 1; i <= n; i++ {
		best := i
		for j := 1; j*j <= i; j++ {
			best = min(best, count[i-j*j])
		}
		count[i] = best + 1
	}
	return count[n]
}
