// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root []lcNode = lcFlat($)
// @out []int32 = $

func inorderTraversal(tree []lcNode) []int32 {
	var size, start [128]int32 // nodes in the subtree, position of its first value; 0 = no node
	res := make([]int32, len(tree)-1)
	for i := len(tree) - 1; i > 0; i-- {
		size[i&127] = size[tree[i].left&127] + size[tree[i].right&127] + 1
	}
	for i := 1; i < len(tree); i++ {
		node := tree[i]
		first := start[i&127]
		at := first + size[node.left&127]
		res[at] = node.val
		start[node.left&127] = first
		start[node.right&127] = at + 1
	}
	return res
}
