// @algo Counts the three values without branches and refills the array instead of swapping elements
func sortColors(nums []int) {
	ones, twos := 0, 0
	for _, x := range nums {
		ones += x & 1
		twos += x >> 1
	}
	zeros := len(nums) - ones - twos
	clear(nums[:zeros])
	fill(nums[zeros:zeros+ones], 1)
	fill(nums[zeros+ones:], 2)
}

func fill(nums []int, x int) {
	for i := range nums {
		nums[i] = x
	}
}
