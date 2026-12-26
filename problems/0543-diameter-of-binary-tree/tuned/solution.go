// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root []lcNode = lcFlat($)

var height [10001]int16 // height[0] = 0: no node

func diameterOfBinaryTree(tree []lcNode) int {
	best := int16(0)
	for i := len(tree) - 1; i > 0; i-- {
		left, right := height[tree[i].left], height[tree[i].right]
		height[i] = max(left, right) + 1
		best = max(best, left+right)
	}
	return int(best)
}
