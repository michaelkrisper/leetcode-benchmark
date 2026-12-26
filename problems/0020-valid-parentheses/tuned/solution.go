// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
const start = 1 << 14

var kinds [2 * start]uint8 // of the open brackets; starts in the middle, bad input can also go down

func isValid(s string) bool {
	top, bad := start, uint8(0)
	kinds[top-1] = 0
	for i := range len(s) {
		c := s[i]
		kind, closing := c>>4, (c+1)>>1&1 // same kind for both brackets of a pair
		kinds[top&(2*start-1)] = kind
		bad |= -closing & (kinds[(top-1)&(2*start-1)] ^ kind)
		top += 1 - 2*int(closing)
	}
	return bad == 0 && top == start
}
