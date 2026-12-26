// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @in preorder []int32 = lcInt32s($)
// @in inorder []int32 = lcInt32s($)
// @out []lcNode = lcMakeTree($)

// The preorder walk goes down to the left until it reaches the next value of the inorder walk.
func buildTree(preorder []int32, inorder []int32) []lcNode {
	var stack [3001]uint16 // nodes without a right child yet
	tree := make([]lcNode, len(preorder)+1)
	tree[0].val = -1 << 31
	top, j := 0, 0
	for k, val := range preorder {
		i, parent := uint16(k+1), uint16(0)
		for tree[stack[top]].val == inorder[j] {
			parent = stack[top]
			top--
			j++
		}
		if parent > 0 {
			tree[parent].right = i
		} else {
			tree[stack[top]].left = i
		}
		tree[i].val = val
		top++
		stack[top] = i
	}
	return tree
}
