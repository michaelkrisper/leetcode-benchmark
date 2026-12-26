// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root []lcNode = lcFlat($)

var size [10001]int16 // nodes in the subtree; size[0] = 0: no node

func kthSmallest(tree []lcNode, k int) int {
	for i := len(tree) - 1; i > 0; i-- {
		size[i] = size[tree[i].left] + size[tree[i].right] + 1
	}
	for node := tree[1]; ; {
		smaller := int(size[node.left])
		switch {
		case k == smaller+1:
			return int(node.val)
		case k <= smaller:
			node = tree[node.left]
		default:
			k -= smaller + 1
			node = tree[node.right]
		}
	}
}
