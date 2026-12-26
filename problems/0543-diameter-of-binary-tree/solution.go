func diameterOfBinaryTree(root *TreeNode) int {
	// level order; backwards, children come before their parents
	nodes := []*TreeNode{root}
	parent := []int{-1}
	for i := 0; i < len(nodes); i++ {
		node := nodes[i]
		if node.Left != nil {
			nodes = append(nodes, node.Left)
			parent = append(parent, i)
		}
		if node.Right != nil {
			nodes = append(nodes, node.Right)
			parent = append(parent, i)
		}
	}
	height := make([]int, len(nodes))
	best := 0
	for i := len(nodes) - 1; i > 0; i-- {
		p := parent[i]
		arm := height[i] + 1
		best = max(best, height[p]+arm)
		height[p] = max(height[p], arm)
	}
	return best
}
