func orangesRotting(grid [][]int) int {
	dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
	m, n := len(grid), len(grid[0])
	rotten := [][2]int{}
	fresh := 0
	for r := range grid {
		for c, x := range grid[r] {
			if x == 2 {
				rotten = append(rotten, [2]int{r, c})
			} else if x == 1 {
				fresh++
			}
		}
	}
	minutes := 0
	for len(rotten) > 0 && fresh > 0 {
		minutes++
		spread := [][2]int{}
		for _, cell := range rotten {
			for _, d := range dirs {
				r, c := cell[0]+d[0], cell[1]+d[1]
				if r >= 0 && r < m && c >= 0 && c < n && grid[r][c] == 1 {
					grid[r][c] = 2
					fresh--
					spread = append(spread, [2]int{r, c})
				}
			}
		}
		rotten = spread
	}
	if fresh > 0 {
		return -1
	}
	return minutes
}
