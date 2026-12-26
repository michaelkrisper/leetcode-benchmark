// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
// @in nums []int32 = lcInt32s($)
// @out []int32 = $

func topKFrequent(nums []int32, k int) []int32 {
	const limit, step = 10000, 512
	var freq [2*limit + 1]uint32
	var classes [100000/step + 1]int
	var exact [step]int
	for _, x := range nums {
		freq[uint32(x+limit)]++
	}
	// k-th largest frequency: first its class, then the exact value
	for _, f := range freq {
		classes[f/step]++
	}
	c, f, rest := len(classes)-1, step-1, k
	for ; classes[c] < rest; c-- {
		rest -= classes[c]
	}
	for _, x := range freq {
		if offset := x - uint32(c*step); offset < step {
			exact[offset]++
		}
	}
	for ; exact[f] < rest; f-- {
		rest -= exact[f]
	}
	least := uint32(c*step + f)
	res := make([]int32, 0, k)
	for v, x := range freq {
		if x >= least {
			res = append(res, int32(v-limit))
		}
	}
	return res
}
