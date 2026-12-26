func subsets(nums []int) [][]int {
	res := make([][]int, 0, 1<<len(nums))
	path := []int{}
	var extend func(start int)
	extend = func(start int) {
		res = append(res, append([]int{}, path...))
		for i := start; i < len(nums); i++ {
			path = append(path, nums[i])
			extend(i + 1)
			path = path[:len(path)-1]
		}
	}
	extend(0)
	return res
}
