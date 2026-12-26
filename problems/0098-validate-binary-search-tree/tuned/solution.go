// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands every child its limits, without a stack or branches
// @in root []lcNode = lcFlat($)

var allowed [10001]struct{ low, high int64 } // exclusive; 0 = no node

func isValidBST(tree []lcNode) bool {
	bad := int64(0)
	allowed[1].low, allowed[1].high = -1<<40, 1<<40
	for i := 1; i < len(tree); i++ {
		node, limit := tree[i], allowed[i]
		val := int64(node.val)
		bad |= (val - limit.low - 1) | (limit.high - val - 1) // negative: not allowed
		allowed[node.left].low, allowed[node.left].high = limit.low, val
		allowed[node.right].low, allowed[node.right].high = val, limit.high
	}
	return bad >= 0
}
