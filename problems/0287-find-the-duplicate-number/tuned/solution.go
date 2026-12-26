// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
// @in nums []int32 = lcInt32s($)

func findDuplicate(nums []int32) int {
	var seen [1 << 11]uint64 // bit set, room for values below 2^17
	for _, x := range nums {
		word, bit := &seen[x>>6&(1<<11-1)], uint64(1)<<(x&63)
		if *word&bit != 0 {
			return int(x)
		}
		*word |= bit
	}
	return 0
}
