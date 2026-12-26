// @algo One block copy (memmove) with a buffer for the smaller part instead of reversing three times
var saved [50000]int

func rotate(nums []int, k int) {
	k %= len(nums)
	front := len(nums) - k
	if k <= front {
		copy(saved[:], nums[front:])
		copy(nums[k:], nums)
		copy(nums, saved[:k])
	} else {
		copy(saved[:], nums[:front])
		copy(nums, nums[front:])
		copy(nums[k:], saved[:front])
	}
}
