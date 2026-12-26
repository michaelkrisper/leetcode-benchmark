// @algo First and last position of each letter in one pass without jumps, then only the at most 26 letters are merged instead of looking at every character again
// @out []int32 = $

import "math/bits"

func partitionLabels(s string) []int32 {
	var first, last [32]int32 // first: position + 1, 0 = no such letter
	var starts [8]uint64      // bit i: a letter occurs for the first time at i
	for i := range len(s) {
		last[s[i]&31] = int32(i)
		first[s[len(s)-1-i]&31] = int32(len(s) - i)
	}
	for _, f := range first {
		if f > 0 {
			starts[(f-1)>>6&7] |= 1 << ((f - 1) & 63)
		}
	}
	res := make([]int32, 0, 26)
	from, end := int32(0), int32(0)
	for w, m := range starts {
		for ; m != 0; m &= m - 1 {
			i := int32(w*64 + bits.TrailingZeros64(m))
			if i > end {
				res = append(res, i-from)
				from = i
			}
			end = max(end, last[s[i]&31])
		}
	}
	return append(res, int32(len(s))-from)
}
