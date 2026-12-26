func findKthLargest(nums []int, k int) int {
	var counts [20001]int // values from -10000 to 10000
	for _, x := range nums {
		counts[x+10000]++
	}
	v := 20000
	for counts[v] < k {
		k -= counts[v]
		v--
	}
	return v - 10000
}
