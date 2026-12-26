func maxSlidingWindow(nums []int, k int) []int {
	window := []int{} // indices with decreasing values, the front is the maximum
	res := make([]int, 0, len(nums)-k+1)
	for i, x := range nums {
		for len(window) > 0 && nums[window[len(window)-1]] <= x {
			window = window[:len(window)-1]
		}
		window = append(window, i)
		if window[0] == i-k {
			window = window[1:]
		}
		if i >= k-1 {
			res = append(res, nums[window[0]])
		}
	}
	return res
}
