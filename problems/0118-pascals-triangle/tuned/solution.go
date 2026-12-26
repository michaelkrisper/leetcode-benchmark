// @algo All rows in one single array instead of 30 separate ones
// @out []int32 = toRows($)

// Row i starts at i * (i + 1) / 2.
func generate(numRows int) []int32 {
	cells := make([]int32, numRows*(numRows+1)/2)
	rest := cells
	var above []int32
	for i := 1; i <= numRows; i++ {
		row := rest[:i]
		rest = rest[i:]
		left := int32(0)
		for j, x := range above {
			row[j] = left + x
			left = x
		}
		row[i-1] = 1
		above = row
	}
	return cells
}

func toRows(cells []int32) [][]int32 {
	rows := [][]int32{}
	for len(cells) > 0 {
		n := len(rows) + 1
		rows = append(rows, cells[:n])
		cells = cells[n:]
	}
	return rows
}
