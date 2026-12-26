// @algo Occupied columns and diagonals as bit masks, mirroring halves the search; all boards are text in one block
// @out boards = toLists($)

import (
	"bytes"
	"math/bits"
)

type boards struct {
	text []byte // all boards one after the other, n rows of n characters each
	n    int
}

var (
	found [352]uint64 // 4 bits per row: column of the queen
	count int
)

func solveNQueens(n int) boards {
	count = 0
	for c := range n / 2 {
		place(n, 1, 1<<c, 2<<c, 1<<c>>1, uint64(c))
	}
	mirrored := count
	if n%2 == 1 {
		place(n, 1, 1<<(n/2), 2<<(n/2), 1<<(n/2)>>1, uint64(n/2))
	}
	all := bytes.Repeat([]byte{'.'}, (count+mirrored)*n*n)
	text := all
	for _, board := range found[:count] {
		for range n {
			text[board&15] = 'Q'
			board >>= 4
			text = text[n:]
		}
	}
	for _, board := range found[:mirrored] {
		for range n {
			text[n-1-int(board&15)] = 'Q'
			board >>= 4
			text = text[n:]
		}
	}
	return boards{all, n}
}

func place(n, row int, cols, left, right uint32, board uint64) {
	if row == n {
		found[count] = board
		count++
		return
	}
	for free := (1<<n - 1) &^ (cols | left | right); free != 0; free &= free - 1 {
		bit := free & -free
		place(n, row+1, cols|bit, (left|bit)<<1, (right|bit)>>1, board|uint64(bits.TrailingZeros32(bit))<<(4*row))
	}
}

func toLists(b boards) [][]string {
	out := [][]string{}
	for i := 0; i < len(b.text); i += b.n * b.n {
		rows := []string{}
		for r := range b.n {
			rows = append(rows, string(b.text[i+r*b.n:][:b.n]))
		}
		out = append(out, rows)
	}
	return out
}
