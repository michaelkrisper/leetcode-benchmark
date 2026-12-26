import "math"

func isValidBST(root *TreeNode) bool {
	// in-order values must increase; iterative because the tree can be 10^4 levels deep
	prev := math.MinInt
	stack := []*TreeNode{}
	cur := root
	for cur != nil || len(stack) > 0 {
		for cur != nil {
			stack = append(stack, cur)
			cur = cur.Left
		}
		cur = stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if cur.Val <= prev {
			return false
		}
		prev = cur.Val
		cur = cur.Right
	}
	return true
}
