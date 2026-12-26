import "slices"

func combinationSum(candidates []int, target int) [][]int {
	slices.Sort(candidates)
	res := [][]int{}
	path := []int{}
	var extend func(start, left int)
	extend = func(start, left int) {
		if left == 0 {
			res = append(res, slices.Clone(path))
			return
		}
		for i := start; i < len(candidates) && candidates[i] <= left; i++ {
			path = append(path, candidates[i])
			extend(i, left-candidates[i])
			path = path[:len(path)-1]
		}
	}
	extend(0, target)
	return res
}
