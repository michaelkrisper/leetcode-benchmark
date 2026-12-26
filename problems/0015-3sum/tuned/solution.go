// @algo Values as a bit set: for each a the mirrored set is shifted and combined with the original, so one step checks 64 (256 with SIMD) values of b at once; triplets one after the other in one array
// @in nums []int32 = lcInt32s($)
// @out [][3]int32 = toLists($)

import "math/bits"

const lim, words = 100000, 2*lim/64 + 2

var (
	counts      [2*lim + 1]uint8 // of each value, at most 3
	has, mirror [words + 2]uint64 // bit v + lim and bit lim - v + 64: value v exists
	found       [][3]int32
)

func threeSum(nums []int32) [][3]int32 {
	for _, v := range nums {
		x, y := v+lim, lim-v+64
		counts[x] = min(3, counts[x]+1)
		has[x/64] |= 1 << (x % 64)
		mirror[y/64] |= 1 << (y % 64)
	}
	found = found[:0]
	if counts[lim] == 3 {
		found = append(found, [3]int32{0, 0, 0})
	}
	for w := range lim/64 + 1 {
		for m := has[w]; m != 0; m &= m - 1 {
			a := int32(w*64+bits.TrailingZeros64(m)) - lim
			if a >= 0 {
				break
			}
			if counts[a+lim] > 1 && -2*a <= lim && counts[lim-2*a] > 0 {
				found = append(found, [3]int32{a, a, -2 * a})
			}
			if a%2 == 0 && counts[lim-a/2] > 1 {
				found = append(found, [3]int32{a, -a / 2, -a / 2})
			}
			match(a)
		}
	}
	for _, v := range nums {
		counts[v+lim], has[(v+lim)/64], mirror[(lim-v+64)/64] = 0, 0, 0
	}
	return append(make([][3]int32, 0, len(found)), found...)
}

// a < b < c: b exists if bit x = b + lim is set, c = -a - b if bit x + a + 64 of the mirror is set.
func match(a int32) {
	low, high := max(a+1, -lim-a)+lim, (-a-1)/2+lim
	first := low / 64
	from := first*64 + a + 64
	shift := uint(from) % 64
	bs := has[first : high/64+1]
	cs := mirror[from/64:][:len(bs)+1]
	c := cs[0]
	for i, b := range bs {
		next := cs[i+1]
		for h := b & (c>>shift | next<<1<<(63-shift)); h != 0; h &= h - 1 {
			x := (first+int32(i))*64 + int32(bits.TrailingZeros64(h))
			if low <= x && x <= high {
				found = append(found, [3]int32{a, x - lim, lim - a - x})
			}
		}
		c = next
	}
}

func toLists(triplets [][3]int32) [][]int32 {
	out := [][]int32{}
	for _, t := range triplets {
		out = append(out, t[:])
	}
	return out
}
