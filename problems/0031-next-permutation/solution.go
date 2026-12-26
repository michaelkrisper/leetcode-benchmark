import "slices"

func nextPermutation(nums []int) {
	i := len(nums) - 1
	for i > 0 && nums[i-1] >= nums[i] {
		i--
	}
	if i > 0 {
		j := len(nums) - 1
		for nums[j] <= nums[i-1] {
			j--
		}
		nums[i-1], nums[j] = nums[j], nums[i-1]
	}
	slices.Reverse(nums[i:])
}
