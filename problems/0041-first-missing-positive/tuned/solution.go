// @algo Ticks off existing numbers in a bit set (12 KB, fits into the L1 cache) instead of moving them around; the first free bit is the answer
// @in nums []int32 = lcInt32s($)

import "math/bits"

func firstMissingPositive(nums []int32) int {
	var seen [1 << 11]uint64 // bit set, room for values below 2^17
	for _, num := range nums {
		x := min(uint32(num)-1, uint32(len(nums)+1)) // too large, zero and negative: the bit after the possible answers
		seen[x>>6&(1<<11-1)] |= 1 << (x & 63)
	}
	w := 0
	for ^seen[w] == 0 {
		w++
	}
	return w*64 + bits.TrailingZeros64(^seen[w]) + 1
}
