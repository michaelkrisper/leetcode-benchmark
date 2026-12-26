func firstMissingPositive(nums []int) int {
	n := len(nums)
	// put every value 1..n at index value - 1
	for i := range nums {
		for nums[i] > 0 && nums[i] <= n && nums[nums[i]-1] != nums[i] {
			j := nums[i] - 1
			nums[i], nums[j] = nums[j], nums[i]
		}
	}
	for i, x := range nums {
		if x != i+1 {
			return i + 1
		}
	}
	return n + 1
}
