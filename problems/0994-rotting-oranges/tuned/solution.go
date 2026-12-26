// @algo The whole grid as a bit mask (11 bits per row): a minute is four shifts instead of a queue
func orangesRotting(grid [][]int) int {
	var fresh, rotten [2]uint64 // rows 0-4 and 5-9, 11 bits per row, the last one stays empty
	for r, row := range grid {
		f, x := 0, 0
		for c, cell := range row {
			f |= (cell & 1) << c
			x |= (cell >> 1) << c
		}
		fresh[r/5%2] |= uint64(f) << (11 * (r % 5))
		rotten[r/5%2] |= uint64(x) << (11 * (r % 5))
	}
	a, b := rotten[0], rotten[1]
	for minutes := 0; ; minutes++ {
		a, b = (a<<1|a>>1|a<<11|a>>11|b<<44)&fresh[0], (b<<1|b>>1|b<<11|b>>11|a>>44)&fresh[1]
		if a|b == 0 {
			if fresh[0]|fresh[1] != 0 {
				return -1
			}
			return minutes
		}
		fresh[0] ^= a
		fresh[1] ^= b
	}
}
