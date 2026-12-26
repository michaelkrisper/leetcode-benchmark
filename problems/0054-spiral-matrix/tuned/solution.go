// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix grid = toGrid($)
// @out []int32 = $
type grid struct {
	cells      []int32
	rows, cols int
}

func spiralOrder(m grid) []int32 {
	res := make([]int32, len(m.cells))
	length, step := [2]int{m.cols, m.rows - 1}, [4]int{1, m.cols, -1, -m.cols}
	at, out := -1, res
	for turn := 0; length[turn&1] > 0; turn++ {
		k, d := length[turn&1], step[turn&3]
		length[turn&1]--
		for i := range out[:k] {
			at += d
			out[i] = m.cells[at]
		}
		out = out[k:]
	}
	return res
}

func toGrid(rows [][]int) grid {
	g := grid{nil, len(rows), len(rows[0])}
	for _, r := range rows {
		g.cells = append(g.cells, lcInt32s(r)...)
	}
	return g
}
