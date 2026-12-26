// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins

import (
	"encoding/binary"
	"math/bits"
)

// 64 cells of a row
type word struct {
	land, first uint64 // cells with land, leftmost cell of each strip
	id          int    // number of the last strip before this word
}

var parent [300 * 150]uint16

func find(x int) int {
	for int(parent[x]) != x {
		up := parent[parent[x]]
		parent[x] = up
		x = int(up)
	}
	return x
}

func numIslands(grid [][]byte) int {
	var above [5]word
	strips, joined := 0, 0
	for _, line := range grid {
		var cells [320]byte
		copy(cells[:], line)
		carry, carryTouch := uint64(0), uint64(0)
		for w := range above {
			land := pack(cells[64*w:][:64])
			row := word{land, land &^ (land<<1 | carry), strips - 1}
			carry = land >> 63
			for end := strips + bits.OnesCount64(row.first); strips < end; strips++ {
				parent[strips] = uint16(strips)
			}
			touch := land & above[w].land
			next := touch >> 63
			touch &^= touch<<1 | carryTouch
			carryTouch = next
			for ; touch != 0; touch &= touch - 1 {
				upTo := touch ^ (touch - 1)
				x := find(row.id + bits.OnesCount64(row.first&upTo))
				y := find(above[w].id + bits.OnesCount64(above[w].first&upTo))
				if x != y {
					joined++
				}
				parent[max(x, y)] = uint16(min(x, y))
			}
			above[w] = row
		}
	}
	return strips - joined
}

// pack returns the lowest bits of 64 cells.
func pack(cells []byte) uint64 {
	land := uint64(0)
	for i := 0; i < 64; i += 8 {
		low := binary.LittleEndian.Uint64(cells[i:]) & 0x0101010101010101
		land |= low * 0x0102040810204080 >> 56 << i
	}
	return land
}
