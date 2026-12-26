// @algo Bit-parallel: one machine word computes 64 cells of a row at once with one addition including the carry

import "math/bits"

const words = 16 // 1000 letters

func longestCommonSubsequence(text1 string, text2 string) int {
	var match [26][words]uint64 // positions of each letter in text1
	for i := range len(text1) {
		match[text1[i]-'a'][i/64] |= 1 << (i & 63)
	}
	var all [words]uint64 // bit i is 0 if the result grows with letter i of text1
	row := all[:(len(text1)+63)/64]
	for w := range row {
		row[w] = ^uint64(0)
	}
	for i := range len(text2) {
		eq := match[text2[i]-'a'][:len(row)]
		sum, carry := uint64(0), uint64(0)
		for w, v := range row {
			sum, carry = bits.Add64(v, v&eq[w], carry)
			row[w] = sum | v&^eq[w]
		}
	}
	res := 0
	for _, v := range row {
		res += bits.OnesCount64(^v)
	}
	return res
}
