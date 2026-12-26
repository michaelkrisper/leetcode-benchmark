// @algo Words as bit masks in groups of the same depth: a whole group grows at once (SIMD); at the end 8 bits are spread to 8 characters, all words in one block
// @out words = toStrings($)

import "encoding/binary"

type words struct {
	words [][2]uint64 // 16 characters each, the first len count
	len   int
}

var groups [2][10][1430]uint16 // [length % 2][open brackets], bit i: bracket i opens

func generateParenthesis(n int) words {
	size := [2][10]int{{1}}
	groups[0][0][0] = 0
	for p := range 2 * n {
		from, to, had, has := &groups[p%2], &groups[1-p%2], &size[p%2], &size[1-p%2]
		for b := range n + 1 {
			has[b] = 0
			if b >= 2*n-p {
				continue
			}
			if b > 0 {
				opened := from[b-1][:had[b-1]]
				grown := to[b][:len(opened)]
				for i, w := range opened {
					grown[i] = w | 1<<p
				}
				has[b] = len(opened)
			}
			has[b] += copy(to[b][has[b]:], from[b+1][:had[b+1]])
		}
	}
	res := make([][2]uint64, size[0][0])
	for i := range res {
		w := uint64(groups[0][0][i])
		res[i] = [2]uint64{brackets(w & 255), brackets(w >> 8)}
	}
	return words{res, 2 * n}
}

// A bracket for each of 8 bits, set = opening.
func brackets(bits uint64) uint64 {
	onePerByte := bits * 0x0101010101010101 & 0x8040201008040201
	open := (onePerByte + 0x7F7F7F7F7F7F7F7F) >> 7 & 0x0101010101010101
	return 0x2929292929292929 - open // ')' is '(' + 1
}

func toStrings(w words) []string {
	out := []string{}
	for _, x := range w.words {
		text := binary.LittleEndian.AppendUint64(binary.LittleEndian.AppendUint64(nil, x[0]), x[1])
		out = append(out, string(text[:w.len]))
	}
	return out
}
