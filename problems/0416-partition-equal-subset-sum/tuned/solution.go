// @algo All reachable sums as a bit set: "+ x" is a shift by x bits, one machine word handles 64 sums at once
func canPartition(nums []int) bool {
	total := 0
	for _, x := range nums {
		total += x
	}
	if total%2 == 1 {
		return false
	}
	half := total / 2
	var all [162]uint64 // bit s + 128: s is a sum of a subset
	all[2] = 1
	sums := all[:half/64+3]
	for _, x := range nums {
		skip, shift := x/64, uint(x)%64
		for w := len(sums) - 1; w >= 2; w-- {
			sums[w] |= sums[w-skip]<<shift | sums[w-skip-1]>>1>>(63-shift)
		}
	}
	return sums[len(sums)-1]>>(half%64)&1 == 1
}
