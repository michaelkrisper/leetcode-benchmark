// @algo Builds the partitions of all suffixes from the back: each one is a fixed row of 16 bytes with the lengths of its pieces, a shift puts the new length in front; no recursion, no small strings
// @out partitions = toLists($)

import (
	"encoding/binary"
	"math/bits"
)

type partitions struct {
	s    string
	rows [][2]uint64 // lengths of the pieces, one byte each
}

var suffixes [1 << 15][2]uint64 // partitions of all suffixes except the whole string

func partition(s string) partitions {
	n, total := len(s), 1
	var first, count [17]int
	var ends [17]uint32 // ends[i] bit e: s[i..e) is a palindrome
	for center := range 2 * n {
		for l, r := center/2, (center+1)/2; l >= 0 && r < n && s[l] == s[r]; l, r = l-1, r+1 {
			ends[l] |= 2 << r
		}
	}
	count[n] = 1
	var res [][2]uint64
	for i := n - 1; i >= 0; i-- {
		for m := ends[i]; m != 0; m &= m - 1 {
			count[i] += count[bits.TrailingZeros32(m)]
		}
		first[i] = total
		var to [][2]uint64
		if i == 0 {
			res = make([][2]uint64, count[0])
			to = res
		} else {
			to = suffixes[total:][:count[i]]
			total += count[i]
		}
		for m := ends[i]; m != 0; m &= m - 1 {
			e := bits.TrailingZeros32(m)
			from := suffixes[first[e]:][:count[e]]
			part, piece := to[:len(from)], uint64(e-i)
			for k, row := range from {
				part[k] = [2]uint64{row[0]<<8 | piece, row[1]<<8 | row[0]>>56}
			}
			to = to[len(from):]
		}
	}
	return partitions{s, res}
}

func toLists(p partitions) [][]string {
	out := [][]string{}
	for _, row := range p.rows {
		lens := binary.LittleEndian.AppendUint64(binary.LittleEndian.AppendUint64(nil, row[0]), row[1])
		pieces, rest := []string{}, p.s
		for k := 0; rest != ""; k++ {
			pieces = append(pieces, rest[:lens[k]])
			rest = rest[lens[k]:]
		}
		out = append(out, pieces)
	}
	return out
}
