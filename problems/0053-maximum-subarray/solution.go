func maxSubArray(nums []int) int {
	best := nums[0]
	cur := 0
	for _, x := range nums {
		cur = max(cur, 0) + x
		best = max(best, cur)
	}
	return best
}
