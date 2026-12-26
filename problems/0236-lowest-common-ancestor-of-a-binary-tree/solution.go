func lowestCommonAncestor(root, p, q *TreeNode) *TreeNode {
	// Depth-first with an explicit path. Once the first node is found, res is its deepest
	// ancestor that is still on the path; the second node must be below it.
	type entry struct {
		node *TreeNode
		step int // children already visited
	}
	path := []entry{{root, 0}}
	var res *TreeNode
	for len(path) > 0 {
		top := &path[len(path)-1]
		node := top.node
		if top.step == 0 && (node == p || node == q) {
			if res != nil {
				return res
			}
			res = node
		}
		if top.step == 2 {
			path = path[:len(path)-1]
			if node == res && len(path) > 0 {
				res = path[len(path)-1].node
			}
			continue
		}
		child := node.Left
		if top.step == 1 {
			child = node.Right
		}
		top.step++
		if child != nil {
			path = append(path, entry{child, 0})
		}
	}
	return res
}
