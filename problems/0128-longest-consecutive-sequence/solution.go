func longestConsecutive(nums []int) int {
	seen := make(map[int]bool, len(nums))
	for _, x := range nums {
		seen[x] = true
	}
	best := 0
	for x := range seen {
		if seen[x-1] { // not the start of a run
			continue
		}
		end := x + 1
		for seen[end] {
			end++
		}
		best = max(best, end-x)
	}
	return best
}
