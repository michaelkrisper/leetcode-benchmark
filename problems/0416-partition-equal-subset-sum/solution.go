func canPartition(nums []int) bool {
	total := 0
	for _, x := range nums {
		total += x
	}
	if total%2 != 0 {
		return false
	}
	half := total / 2
	possible := make([]bool, half+1) // sums of subsets of the numbers so far
	possible[0] = true
	for _, x := range nums {
		for s := half; s >= x; s-- {
			if possible[s-x] {
				possible[s] = true
			}
		}
	}
	return possible[half]
}
