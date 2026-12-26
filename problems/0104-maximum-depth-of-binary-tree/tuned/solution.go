// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root []lcNode = lcFlat($)

func maxDepth(tree []lcNode) int {
	var depth [10001]int16 // 0 = no node
	best := int16(0)
	depth[1] = 1
	for i := 1; i < len(tree); i++ {
		d := depth[i]
		best = max(best, d)
		depth[tree[i].left] = d + 1
		depth[tree[i].right] = d + 1
	}
	return int(best)
}
