func rob(nums []int) int {
	prev, cur := 0, 0 // best loot without and with the last house considered
	for _, x := range nums {
		prev, cur = cur, max(cur, prev+x)
	}
	return cur
}
