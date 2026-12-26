// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @out []combo = toLists($)

import "math/bits"

type combo struct {
	size uint8
	vals [23]int8
}

var (
	reach [64]uint64 // reach[c]: bit s = s is a sum of candidates >= c
	found [150]combo
	path  combo
)

func combinationSum(candidates []int, target int) []combo {
	set, sums := uint64(0), uint64(1)
	for _, c := range candidates {
		set |= 1 << c
	}
	set &= 2<<target - 1
	for c := target; c > 1; c-- {
		if set>>c&1 == 0 {
			continue
		}
		for s := c; s <= target; s *= 2 {
			sums |= sums << s
		}
		reach[c] = sums
	}
	n := extend(0, set, target)
	return append(make([]combo, 0, n), found[:n]...)
}

func extend(n int, candidates uint64, left int) int {
	for ; candidates != 0; candidates &= candidates - 1 {
		c := bits.TrailingZeros64(candidates)
		sums := reach[c&63]
		if sums>>(left&63)&1 == 0 {
			break
		}
		if sums>>((left-c)&63)&1 == 0 {
			continue
		}
		path.vals[path.size] = int8(c)
		path.size++
		if left == c {
			found[n] = path
			n++
		} else {
			n = extend(n, candidates, left-c)
		}
		path.size--
	}
	return n
}

func toLists(combos []combo) [][]int {
	out := [][]int{}
	for _, c := range combos {
		list := []int{}
		for _, x := range c.vals[:c.size] {
			list = append(list, int(x))
		}
		out = append(out, list)
	}
	return out
}
