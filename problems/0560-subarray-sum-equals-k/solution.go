func subarraySum(nums []int, k int) int {
	counts := map[int]int{0: 1} // how often each prefix sum occurred
	total, res := 0, 0
	for _, x := range nums {
		total += x
		res += counts[total-k]
		counts[total]++
	}
	return res
}
