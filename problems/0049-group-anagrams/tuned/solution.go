// @algo Counts the letters of a word with SIMD in one register (26 counters of 8 bits) and looks the counts up in a flat hash table; the groups are stored one after the other in one array
// @out groups = toLists($)

import "simd/archsimd"

const maxn, slots = 10000, 1 << 15

type groups struct {
	strs []string // all groups one after the other
	ends []int32  // end of each group
}

var (
	one    = [64]uint8{31: 1}
	table  [slots]uint16   // number of the group + 1
	counts [maxn][4]uint64 // number of a, b, c, ... in 8 bits each
	group  [maxn]uint16
)

func groupAnagrams(strs []string) groups {
	clear(table[:])
	starts := make([]int32, len(strs)+1)
	size := 0
	for i, s := range strs {
		var sum archsimd.Uint8x32
		for j := range len(s) {
			sum = sum.Add(archsimd.LoadUint8x32(one[(31+'a'-s[j])&31:]))
		}
		var w [4]uint64
		sum.AsUint64x4().StoreArray(&w)
		slot := (w[0]*0x9E3779B97F4A7C15 + w[1]*0xC2B2AE3D27D4EB4F + w[2]*0x165667B19E3779F9 + w[3]*0xD6E8FEB86659FD93) >> 49
		for table[slot] != 0 && counts[table[slot]-1] != w {
			slot = (slot + 1) % slots
		}
		if table[slot] == 0 {
			counts[size] = w
			size++
			table[slot] = uint16(size)
		}
		group[i] = table[slot] - 1
		starts[table[slot]]++
	}
	starts = starts[:size+1]
	for g := range size {
		starts[g+1] += starts[g]
	}
	res := groups{make([]string, len(strs)), append([]int32(nil), starts[1:]...)}
	for i, s := range strs {
		at := &starts[group[i]]
		res.strs[*at] = s
		*at++
	}
	return res
}

func toLists(g groups) [][]string {
	out := make([][]string, len(g.ends))
	start := int32(0)
	for i, end := range g.ends {
		out[i] = g.strs[start:end]
		start = end
	}
	return out
}
