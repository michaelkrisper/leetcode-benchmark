func majorityElement(nums []int) int {
	candidate, votes := 0, 0
	for _, x := range nums {
		if votes == 0 {
			candidate = x
		}
		if x == candidate {
			votes++
		} else {
			votes--
		}
	}
	return candidate
}
