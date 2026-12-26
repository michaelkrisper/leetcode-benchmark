// @algo Every permutation is a fixed row of 8 bytes; the new number is inserted into all rows at once with a mask and a shift (SIMD), all in one block
// @out rows = toLists($)

type rows struct {
	rows []uint64 // eight int8 each, the first len count
	len  int
}

func permute(nums []int) rows {
	total, size := 1, 1
	for k := range nums {
		total *= k + 1
	}
	res := make([]uint64, total)
	for k, num := range nums {
		first := res[:size]
		for at := k; at >= 0; at-- { // position of the new number
			before, x := uint64(1)<<(8*at)-1, uint64(uint8(num))<<(8*at)
			to := res[at*size:][:len(first)]
			for i, row := range first {
				to[i] = row&before | row&^before<<8 | x
			}
		}
		size *= k + 1
	}
	return rows{res, len(nums)}
}

func toLists(r rows) [][]int {
	out := [][]int{}
	for _, row := range r.rows {
		list := []int{}
		for k := range r.len {
			list = append(list, int(int8(row>>(8*k))))
		}
		out = append(out, list)
	}
	return out
}
