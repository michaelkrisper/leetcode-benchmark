type frame struct {
	node *TreeNode
	done bool
}

func maxPathSum(root *TreeNode) int {
	best := root.Val
	gains := []int{} // best downward path sum (at least 0) of every finished subtree
	stack := []frame{{root, false}}
	for len(stack) > 0 {
		f := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if f.node == nil {
			gains = append(gains, 0)
		} else if !f.done {
			stack = append(stack, frame{f.node, true}, frame{f.node.Right, false}, frame{f.node.Left, false})
		} else {
			n := len(gains)
			left, right := gains[n-2], gains[n-1]
			best = max(best, f.node.Val+left+right)
			gains = append(gains[:n-2], max(0, f.node.Val+max(left, right)))
		}
	}
	return best
}
