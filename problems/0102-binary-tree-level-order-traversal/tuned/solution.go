// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root []lcNode = lcFlat($)
// @out levels = toLists($)

type levels struct {
	vals []int32 // all levels one after the other
	ends []int32 // end of each level
}

func levelOrder(tree []lcNode) levels {
	var depth [2048]uint16 // 0 = no node
	var start [2049]int32
	n := uint16(0)
	for i := 1; i < len(tree); i++ {
		d := depth[i&2047] + 1
		start[d&2047]++
		n = max(n, d)
		depth[tree[i].left&2047] = d
		depth[tree[i].right&2047] = d
	}
	for d := range int(n) {
		start[d+1] += start[d]
	}
	res := levels{make([]int32, len(tree)-1), append([]int32(nil), start[1:n+1]...)}
	for i := 1; i < len(tree); i++ {
		at := &start[depth[i&2047]&2047]
		res.vals[*at] = tree[i].val
		*at++
	}
	return res
}

func toLists(l levels) [][]int32 {
	out := make([][]int32, len(l.ends))
	start := int32(0)
	for i, end := range l.ends {
		out[i] = l.vals[start:end]
		start = end
	}
	return out
}
