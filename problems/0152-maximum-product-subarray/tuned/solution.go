// @algo Runs from both ends in one loop: the best product always starts or ends at a border or a zero; no branches
// @in nums []int32 = lcInt32s($)

func maxProduct(nums []int32) int {
	left, right, best := int32(1), int32(1), nums[0] // products since the last zero from both ends
	for i, x := range nums {
		left *= x
		right *= nums[len(nums)-1-i]
		best = max(best, left, right)
		if left == 0 {
			left = 1
		}
		if right == 0 {
			right = 1
		}
	}
	return int(best)
}
