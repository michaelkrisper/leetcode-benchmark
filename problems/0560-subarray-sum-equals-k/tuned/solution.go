// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
// @in nums []int32 = lcInt32s($)

var table []uint16 // kept between calls

func subarraySum(nums []int32, k int) int {
	lo, hi, sum := 0, 0, 0
	for _, x := range nums {
		sum += int(x)
		lo, hi = min(lo, sum), max(hi, sum)
	}
	size := hi - lo + max(k, -k) + 1
	if max(k, -k) > hi-lo {
		return 0
	}
	if size > len(table) {
		table = make([]uint16, size)
	}
	starts := table[:size] // at sum + k: earlier prefix sums equal to sum
	clear(starts)
	sum = -lo + max(-k, 0)
	starts[sum+k] = 1
	res := 0
	for _, x := range nums {
		sum += int(x)
		res += int(starts[sum])
		starts[sum+k]++
	}
	return res
}
