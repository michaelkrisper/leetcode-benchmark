func buildTree(preorder []int, inorder []int) *TreeNode {
	root := &TreeNode{Val: preorder[0]}
	stack := []*TreeNode{root} // nodes whose right subtree is still open
	j := 0
	for _, val := range preorder[1:] {
		node := &TreeNode{Val: val}
		parent := stack[len(stack)-1]
		if parent.Val != inorder[j] {
			parent.Left = node
		} else {
			for len(stack) > 0 && stack[len(stack)-1].Val == inorder[j] {
				parent = stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				j++
			}
			parent.Right = node
		}
		stack = append(stack, node)
	}
	return root
}
