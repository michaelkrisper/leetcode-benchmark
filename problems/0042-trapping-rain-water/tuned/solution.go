// @algo Same as the normal solution: two simple passes and blocks with SIMD were slower here
func trap(height []int) int {
	lo, hi := 0, len(height)-1
	maxLo, maxHi, water := 0, 0, 0
	for lo < hi {
		if height[lo] < height[hi] {
			maxLo = max(maxLo, height[lo])
			water += maxLo - height[lo]
			lo++
		} else {
			maxHi = max(maxHi, height[hi])
			water += maxHi - height[hi]
			hi--
		}
	}
	return water
}
