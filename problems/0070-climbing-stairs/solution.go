func climbStairs(n int) int {
	prev, cur := 0, 1
	for ; n > 0; n-- {
		prev, cur = cur, prev+cur
	}
	return cur
}
