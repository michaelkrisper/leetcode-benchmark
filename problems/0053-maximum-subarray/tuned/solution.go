// @algo SIMD: 8 strips of the array at once, prefix sums with minimum, maximum and best subarray per strip, combined at the end
// @in nums []int32 = lcInt32s($)

import "simd/archsimd"

func maxSubArray(nums []int32) int {
	size := len(nums) / 32 * 4 // 8 strips of this length, one per lane
	var sum, low archsimd.Int32x8 // prefix sums of the strips
	high := archsimd.BroadcastInt32x8(-1 << 31)
	best := high
	var strips [8][]int32
	for s := range strips {
		strips[s] = nums[s*size:][:size]
	}
	for i := 0; i+4 <= size; i += 4 {
		load := func(s int) archsimd.Int32x8 {
			var v archsimd.Int32x8
			return v.SetLo(archsimd.LoadInt32x4(strips[s][i:])).SetHi(archsimd.LoadInt32x4(strips[s+4][i:]))
		}
		a, b, c, d := load(0), load(1), load(2), load(3)
		ab, cd := a.InterleaveLoGrouped(b).AsInt64x4(), c.InterleaveLoGrouped(d).AsInt64x4()
		ab2, cd2 := a.InterleaveHiGrouped(b).AsInt64x4(), c.InterleaveHiGrouped(d).AsInt64x4()
		for _, row := range [4]archsimd.Int32x8{
			ab.InterleaveLoGrouped(cd).AsInt32x8(), ab.InterleaveHiGrouped(cd).AsInt32x8(),
			ab2.InterleaveLoGrouped(cd2).AsInt32x8(), ab2.InterleaveHiGrouped(cd2).AsInt32x8(),
		} {
			sum = sum.Add(row)
			best = best.Max(sum.Sub(low))
			low = low.Min(sum)
			high = high.Max(sum)
		}
	}
	var sums, lows, highs, bests [8]int32
	sum.StoreArray(&sums)
	low.StoreArray(&lows)
	high.StoreArray(&highs)
	best.StoreArray(&bests)
	total, lowest, res := int32(0), int32(0), int32(-1<<31)
	for i := 0; i < 8 && size > 0; i++ {
		res = max(res, bests[i], total+highs[i]-lowest)
		lowest = min(lowest, total+lows[i])
		total += sums[i]
	}
	for _, x := range nums[8*size:] {
		total += x
		res = max(res, total-lowest)
		lowest = min(lowest, total)
	}
	return int(res)
}
