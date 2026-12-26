func numIslands(grid [][]byte) int {
	rows, cols := len(grid), len(grid[0])
	dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
	count := 0
	stack := [][2]int{}
	for r := range grid {
		for c := range grid[r] {
			if grid[r][c] != '1' {
				continue
			}
			// sink the whole island
			count++
			grid[r][c] = '0'
			stack = append(stack, [2]int{r, c})
			for len(stack) > 0 {
				cell := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				for _, d := range dirs {
					ny, nx := cell[0]+d[0], cell[1]+d[1]
					if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == '1' {
						grid[ny][nx] = '0'
						stack = append(stack, [2]int{ny, nx})
					}
				}
			}
		}
	}
	return count
}
