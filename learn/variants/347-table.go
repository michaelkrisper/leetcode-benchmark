func topKFrequent(nums []int, k int) []int {
	var counts [20001]int // values from -10000 to 10000
	for _, x := range nums {
		counts[x+10000]++
	}
	buckets := make([][]int, len(nums)+1) // values by frequency
	for v, count := range counts {
		if count > 0 {
			buckets[count] = append(buckets[count], v-10000)
		}
	}
	res := []int{}
	for count := len(nums); len(res) < k; count-- {
		res = append(res, buckets[count]...)
	}
	return res
}
