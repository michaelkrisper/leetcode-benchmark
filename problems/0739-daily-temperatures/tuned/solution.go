// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
// @in temperatures []int32 = lcInt32s($)
// @out []int32 = $

import "math/bits"

func dailyTemperatures(temperatures []int32) []int32 {
	var day [128]int32 // next day with each temperature - 30; place 71: no warmer day
	// temperatures that a day before could be waiting for
	low, high := uint64(0), uint64(1<<(71-64))
	res := make([]int32, len(temperatures))
	for i := len(temperatures) - 1; i >= 0; i-- {
		t := uint(temperatures[i]-30) & 127
		day[71] = int32(i)
		if t < 64 {
			low &= ^uint64(1) << (t & 63)
		} else {
			low = 0
			high &= ^uint64(1) << (t & 63)
		}
		next := 64 + bits.TrailingZeros64(high)
		if low != 0 {
			next = bits.TrailingZeros64(low)
		}
		res[i] = day[next&127] - int32(i)
		if t < 64 {
			low |= 1 << (t & 63)
		} else {
			high |= 1 << (t & 63)
		}
		day[t] = int32(i)
	}
	return res
}
