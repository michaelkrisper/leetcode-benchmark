// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
func isMatch(s string, p string) bool {
	var letters [256]uint32
	any, star, bit := uint32(0), uint32(0), uint32(1) // bit j: part j of the pattern (a letter with its star)
	for i := range len(p) {
		switch c := p[i]; c {
		case '*':
			star |= bit >> 1
			continue
		case '.':
			any |= bit
		default:
			letters[c] |= bit
		}
		bit <<= 1
	}
	// Starred parts can be skipped: adding star carries a set bit through all following starred parts.
	state := 1 | ((1&star + star) ^ star)
	for i := range len(s) {
		hit := state & (letters[s[i]] | any)
		state = hit&star | hit&^star<<1
		state |= (state&star + star) ^ star
	}
	return state&bit != 0
}
