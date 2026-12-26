// @algo Linear SIMD search instead of a binary search: the first end that is not smaller than x, 8 comparisons at once
// @in nums []int32 = lcInt32s($)

import (
	"math/bits"
	"simd/archsimd"
)

func lengthOfLIS(nums []int32) int {
	var all [2508]int32 // smallest end of an increasing subsequence of length 1, 2, ...
	for i := range all {
		all[i] = 1 << 30
	}
	size := 0
	for _, x := range nums {
		eight := archsimd.BroadcastInt32x8(x)
		at := 0
		for {
			larger := archsimd.LoadInt32x8(all[at:]).GreaterEqual(eight).ToBits()
			if larger != 0 {
				at += bits.TrailingZeros8(larger)
				break
			}
			at += 8
		}
		all[at] = x
		size = max(size, at+1)
	}
	return size
}
