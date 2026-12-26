// @algo Guesses a random element and counts it with SIMD: two tries are enough on average, because more than half of the elements are equal
// @in nums []int32 = lcInt32s($)

import (
	"math/rand/v2"
	"simd/archsimd"
)

func majorityElement(nums []int32) int {
	for {
		x := nums[rand.IntN(len(nums))]
		if count(nums, x) > len(nums)/2 {
			return int(x)
		}
	}
}

func count(nums []int32, x int32) int {
	var hits archsimd.Int32x8 // negative, 8 counters
	eight := archsimd.BroadcastInt32x8(x)
	for ; len(nums) >= 8; nums = nums[8:] {
		hits = hits.Add(archsimd.LoadInt32x8(nums).Equal(eight).ToInt32x8())
	}
	var counts [8]int32
	hits.StoreArray(&counts)
	n := 0
	for _, c := range counts {
		n -= int(c)
	}
	for _, y := range nums {
		if x == y {
			n++
		}
	}
	return n
}
