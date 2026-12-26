import "slices"

func longestConsecutive(nums []int) int {
	slices.Sort(nums)
	best, start := min(1, len(nums)), 0
	for i := 1; i < len(nums); i++ {
		if nums[i] == nums[i-1] {
			start++
		} else if nums[i] != nums[i-1]+1 {
			start = i
		}
		best = max(best, i-start+1)
	}
	return best
}
