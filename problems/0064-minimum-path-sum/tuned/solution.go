// @algo Computes four rows at once: within a row every step has to wait for the previous one, four rows side by side keep the CPU busy
func minPathSum(grid [][]int) int {
	const inf = 1 << 40
	n := len(grid[0])
	best := make([]int, n) // cheapest path to each cell of the row above
	for i := range best[1:] {
		best[i+1] = inf
	}
	for ; len(grid) >= 4; grid = grid[4:] {
		r0, r1, r2, r3 := grid[0][:n], grid[1][:n], grid[2][:n], grid[3][:n]
		a, b, c, d := inf, inf, inf, inf
		for i, top := range best {
			a = min(a, top) + r0[i]
			b = min(b, a) + r1[i]
			c = min(c, b) + r2[i]
			d = min(d, c) + r3[i]
			best[i] = d
		}
	}
	for _, row := range grid {
		a := inf
		for i, top := range best {
			a = min(a, top) + row[i]
			best[i] = a
		}
	}
	return best[n-1]
}
