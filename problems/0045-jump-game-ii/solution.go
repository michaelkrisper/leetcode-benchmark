func jump(nums []int) int {
	jumps, end, farthest := 0, 0, 0
	for i := 0; i < len(nums)-1; i++ {
		farthest = max(farthest, i+nums[i])
		if i == end { // everything reachable with the current number of jumps is seen
			jumps++
			end = farthest
		}
	}
	return jumps
}
