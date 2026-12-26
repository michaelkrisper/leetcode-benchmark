func moveZeroes(nums []int) {
	pos := 0 // where the next non-zero element goes
	for i := range nums {
		if nums[i] != 0 {
			nums[i], nums[pos] = nums[pos], nums[i]
			pos++
		}
	}
}
