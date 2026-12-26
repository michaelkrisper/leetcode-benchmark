// @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area; the jump is well predicted
// @in height []int32 = lcInt32s($)

func maxArea(height []int32) int {
	l, r, best := 0, len(height)-1, 0
	for l < r {
		left, right := height[l], height[r]
		low := min(left, right)
		best = max(best, int(low)*(r-l))
		if left == low {
			for l < r && height[l] <= low {
				l++
			}
		} else {
			for l < r && height[r] <= low {
				r--
			}
		}
	}
	return best
}
