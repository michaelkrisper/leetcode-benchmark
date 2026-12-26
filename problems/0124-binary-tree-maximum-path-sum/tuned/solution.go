// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root []lcNode = lcFlat($)

var gain [30001]int32 // best path down from the node, at least 0; gain[0] = 0: no node

func maxPathSum(tree []lcNode) int {
	best := int32(-1 << 31)
	for i := len(tree) - 1; i > 0; i-- {
		node := tree[i]
		left, right := gain[node.left], gain[node.right]
		gain[i] = max(0, node.val+max(left, right))
		best = max(best, node.val+left+right)
	}
	return int(best)
}
