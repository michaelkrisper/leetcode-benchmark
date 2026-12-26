func maxArea(height []int) int {
	lo, hi := 0, len(height)-1
	best := 0
	for lo < hi {
		width := hi - lo
		var h int
		if height[lo] < height[hi] {
			h = height[lo]
			lo++
		} else {
			h = height[hi]
			hi--
		}
		best = max(best, h*width)
	}
	return best
}
