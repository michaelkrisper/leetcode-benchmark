// @algo Two runs towards each other in one loop: the CPU computes the product chains from the left and from the right in parallel, then both run to the end
// @in nums []int32 = lcInt32s($)
// @out []int32 = $

func productExceptSelf(nums []int32) []int32 {
	n := len(nums)
	res := make([]int32, n)
	left, right := int32(1), int32(1) // products of all numbers before i and after j
	i, j := 0, n-1
	for ; i < j; i, j = i+1, j-1 {
		res[i] = left
		res[j] = right
		left *= nums[i]
		right *= nums[j]
	}
	if i == j {
		res[i] = left * right
		left *= nums[i]
		right *= nums[i]
		i, j = i+1, j-1
	}
	for ; j >= 0; i, j = i+1, j-1 {
		res[i] *= left
		res[j] *= right
		left *= nums[i]
		right *= nums[j]
	}
	return res
}
