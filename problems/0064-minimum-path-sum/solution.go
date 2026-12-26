import "math"

func minPathSum(grid [][]int) int {
	n := len(grid[0])
	cost := make([]int, n)
	for j := 1; j < n; j++ {
		cost[j] = math.MaxInt
	}
	for _, row := range grid {
		cost[0] += row[0]
		for j := 1; j < n; j++ {
			cost[j] = min(cost[j], cost[j-1]) + row[j]
		}
	}
	return cost[n-1]
}
