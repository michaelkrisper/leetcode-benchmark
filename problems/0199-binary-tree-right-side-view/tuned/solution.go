// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root []lcNode = lcFlat($)
// @out []int32 = $

func rightSideView(tree []lcNode) []int32 {
	var depth [128]uint8 // 0 = no node
	var view [128]int32
	levels := uint8(0)
	for i := 1; i < len(tree); i++ {
		d := depth[i&127]
		view[d&127] = tree[i].val
		levels = max(levels, d+1)
		depth[tree[i].left&127] = d + 1
		depth[tree[i].right&127] = d + 1
	}
	return append(make([]int32, 0, levels), view[:levels]...)
}
