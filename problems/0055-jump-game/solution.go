func canJump(nums []int) bool {
	farthest := 0
	for i, x := range nums {
		if i > farthest {
			return false
		}
		farthest = max(farthest, i+x)
	}
	return true
}
