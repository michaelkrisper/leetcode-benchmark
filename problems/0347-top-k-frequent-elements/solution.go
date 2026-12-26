func topKFrequent(nums []int, k int) []int {
	counts := map[int]int{}
	for _, x := range nums {
		counts[x]++
	}
	buckets := make([][]int, len(nums)+1) // values by frequency
	for x, count := range counts {
		buckets[count] = append(buckets[count], x)
	}
	res := []int{}
	for count := len(nums); len(res) < k; count-- {
		res = append(res, buckets[count]...)
	}
	return res
}
