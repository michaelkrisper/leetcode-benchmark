// @algo Bitparallel nach Myers: Ein Maschinenwort rechnet 64 Zellen einer Spalte auf einmal
const words = 8 // 500 letters

func minDistance(word1 string, word2 string) int {
	m := len(word1)
	if m == 0 {
		return len(word2)
	}
	n, top, dist := (m+63)/64, (m-1)&63, m
	var match [26][words]uint64 // positions of each letter in word1
	for i := range m {
		match[word1[i]-'a'][i/64] |= 1 << (i & 63)
	}
	var up, down [words]uint64 // cells one more or one less than the cell above
	for w := range up {
		up[w] = ^uint64(0)
	}
	for i := range len(word2) {
		eq := &match[word2[i]-'a']
		right, left, more, less := uint64(0), uint64(0), uint64(1), uint64(0) // cells one more or less than their left neighbor
		for w := range eq[:n] {
			u, d := up[w], down[w]
			diag, e := eq[w]|d, eq[w]|less
			same := ((e&u + u) ^ u) | e
			right = d | ^(same | u)
			left = u & same
			r, l := right<<1|more, left<<1|less
			more, less = right>>63, left>>63
			up[w] = l | ^(diag | r)
			down[w] = r & diag
		}
		dist += int(right>>top&1) - int(left>>top&1)
	}
	return dist
}
