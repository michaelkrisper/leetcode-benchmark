// @algo The amounts reachable with n coins as a bit set: one more coin is a shift by its value
// @in coins []int32 = lcInt32s($)

func coinChange(coins []int32, amount int) int {
	if amount == 0 {
		return 0
	}
	var a, b [10000/64 + 1]uint64
	reach, next := a[:amount/64+1], b[:amount/64+1] // bit a: amount a is possible with at most n coins
	reach[0] = 1
	for n := 1; ; n++ {
		copy(next, reach)
		for _, coin := range coins {
			if int(coin) > amount {
				continue
			}
			shift := uint(coin) & 63
			target := next[coin>>6:]
			from := reach[:len(target)]
			prev := uint64(0)
			for w, r := range from {
				target[w] |= r<<shift | prev>>1>>(63-shift)
				prev = r
			}
		}
		if next[amount/64]>>(amount&63)&1 == 1 {
			return n
		}
		if a == b {
			return -1
		}
		copy(reach, next)
	}
}
