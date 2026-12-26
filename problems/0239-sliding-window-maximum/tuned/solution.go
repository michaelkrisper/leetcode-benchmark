// @algo SIMD: doubles the window width in each pass (maximum of two half windows), 16 short numbers at once
// @in nums []int16 = toInt16s($)
// @out []int16 = $

import "simd/archsimd"

func maxSlidingWindow(nums []int16, k int) []int16 {
	best := append([]int16(nil), nums...) // maximum of the next width numbers
	for width, step := 1, 0; width < k; width += step {
		step = min(width, k-width)
		n := len(best) - step
		i := 0
		for ; i+16 <= n; i += 16 {
			x := archsimd.LoadInt16x16(best[i:])
			x.Max(archsimd.LoadInt16x16(best[i+step:])).Store(best[i:])
		}
		for ; i < n; i++ {
			best[i] = max(best[i], best[i+step])
		}
		best = best[:n]
	}
	return best
}

func toInt16s(nums []int) []int16 {
	out := make([]int16, len(nums))
	for i, x := range nums {
		out[i] = int16(x)
	}
	return out
}
