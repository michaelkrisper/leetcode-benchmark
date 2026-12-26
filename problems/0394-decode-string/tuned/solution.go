// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once

import "strings"

type group struct{ start, times int }

func decodedLength(s string) int {
	var open [16]group
	depth, count, n := 0, 0, 0
	for i := range len(s) {
		switch c := s[i]; {
		case c >= 'a':
			n++
		case c <= '9':
			count = 10*count + int(c-'0')
		case c == '[':
			open[depth] = group{n, count}
			depth++
			count = 0
		default:
			depth--
			g := open[depth]
			n = g.start + (n-g.start)*g.times
		}
	}
	return n
}

func decodeString(s string) string {
	var out strings.Builder // unlike make([]byte, n) it does not zero the memory, and String() does not copy
	out.Grow(decodedLength(s))
	var open [16]group
	depth, count := 0, 0
	for i := range len(s) {
		switch c := s[i]; {
		case c >= 'a':
			out.WriteByte(c)
		case c <= '9':
			count = 10*count + int(c-'0')
		case c == '[':
			open[depth] = group{out.Len(), count}
			depth++
			count = 0
		default:
			depth--
			g := open[depth]
			have := out.Len() - g.start
			for all := have * g.times; have < all; {
				n := min(have, all-have)
				out.WriteString(out.String()[g.start : g.start+n])
				have += n
			}
		}
	}
	return out.String()
}
