func maxProduct(nums []int) int {
	best := nums[0]
	hi, lo := 1, 1 // largest and smallest product of a subarray ending here
	for _, x := range nums {
		if x < 0 {
			hi, lo = lo, hi
		}
		hi = max(x, hi*x)
		lo = min(x, lo*x)
		best = max(best, hi)
	}
	return best
}
