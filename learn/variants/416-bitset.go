func canPartition(nums []int) bool {
	total := 0
	for _, x := range nums {
		total += x
	}
	if total%2 != 0 {
		return false
	}
	half := total / 2
	possible := make([]uint64, half/64+1) // bit s: s is a sum of a subset
	possible[0] = 1
	for _, x := range nums {
		skip, shift := x/64, x%64
		for w := len(possible) - 1; w >= skip; w-- {
			moved := possible[w-skip] << shift
			if w > skip {
				moved |= possible[w-skip-1] >> (64 - shift)
			}
			possible[w] |= moved
		}
	}
	return possible[half/64]>>(half%64)&1 == 1
}
