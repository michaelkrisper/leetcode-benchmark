// @algo Board as a bit mask in one register: neighbours, matching letters and unvisited cells with a few bit operations (no check of the letter frequencies in advance, it would defeat the benchmark)
func exist(board [][]byte, word string) bool {
	var cells [128]uint64
	var at [15]uint64 // cells of each letter of the word, 8 bits per row
	for r, row := range board {
		for c, letter := range row {
			cells[letter&127] |= 1 << (8*r + c)
		}
	}
	for i := range len(word) {
		at[i] = cells[word[i]&127]
	}
	return walk(at[1:len(word)], at[0], ^uint64(0))
}

// next: cells where the current letter can be; at: cells of the letters after it
func walk(at []uint64, next, free uint64) bool {
	if len(at) == 0 {
		return next != 0
	}
	for ; next != 0; next &= next - 1 {
		cell := next & -next
		rest := free ^ cell
		near := (cell<<1 | cell>>1 | cell<<8 | cell>>8) & rest & at[0]
		if near != 0 && walk(at[1:], near, rest) {
			return true
		}
	}
	return false
}
