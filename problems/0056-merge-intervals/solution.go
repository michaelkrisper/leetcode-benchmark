import "slices"

func merge(intervals [][]int) [][]int {
	slices.SortFunc(intervals, func(a, b []int) int { return a[0] - b[0] })
	res := [][]int{}
	for _, interval := range intervals {
		if len(res) > 0 && interval[0] <= res[len(res)-1][1] {
			last := res[len(res)-1]
			last[1] = max(last[1], interval[1])
		} else {
			res = append(res, []int{interval[0], interval[1]})
		}
	}
	return res
}
