func maxArea(height []int) int {
	lo, hi := 0, len(height)-1
	best := 0
	for lo < hi {
		width := hi - lo
		h := min(height[lo], height[hi])
		best = max(best, h*width)
		for lo < hi && height[lo] <= h {
			lo++
		}
		for lo < hi && height[hi] <= h {
			hi--
		}
	}
	return best
}
