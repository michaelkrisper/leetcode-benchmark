// @algo Counting instead of sorting: first 157 coarse classes, then only the class with the result in detail
// @in nums []int32 = lcInt32s($)

func findKthLargest(nums []int32, k int) int {
	const limit = 10000
	var classes [limit*2/128 + 1]int
	var exact [128]int
	for _, x := range nums {
		classes[uint32(x+limit)/128]++
	}
	c, v := len(classes)-1, 127
	for ; classes[c] < k; c-- {
		k -= classes[c]
	}
	least := int32(128*c - limit)
	for _, x := range nums {
		if offset := uint32(x - least); offset < 128 {
			exact[offset]++
		}
	}
	for ; exact[v] < k; v-- {
		k -= exact[v]
	}
	return int(least) + v
}
